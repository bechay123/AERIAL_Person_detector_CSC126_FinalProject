# 🔧 Troubleshooting Guide

## Table of Contents

- [Installation Issues](#installation-issues)
- [Running Issues](#running-issues)
- [Camera Issues](#camera-issues)
- [Model Issues](#model-issues)
- [Performance Issues](#performance-issues)
- [Network/API Issues](#networkapi-issues)

---

## Installation Issues

### Issue: "execution of scripts is disabled on this system"

**Error:**

```
.\venv\Scripts\Activate.ps1 : File cannot be loaded because running scripts is disabled
```

**Solution:**

```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activating again
.\.venv\Scripts\Activate.ps1
```

---

### Issue: "No module named 'ultralytics'"

**Solution:**

```powershell
# 1. Make sure virtual environment is activated (you should see .venv in prompt)
.\.venv\Scripts\Activate.ps1

# 2. Upgrade pip
python -m pip install --upgrade pip

# 3. Install requirements
cd backend
pip install -r requirements.txt

# 4. Verify installation
pip list | findstr ultralytics
```

---

### Issue: "pip install fails with SSL error"

**Solution:**

```powershell
# Try installing with trusted host
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

# Or upgrade pip first
python -m pip install --upgrade pip
```

---

### Issue: "npm install fails"

**Solution:**

```powershell
# 1. Delete old installations
cd frontend
rm -rf node_modules
rm package-lock.json

# 2. Clear npm cache
npm cache clean --force

# 3. Reinstall
npm install

# 4. If still fails, try with legacy peer deps
npm install --legacy-peer-deps
```

---

## Running Issues

### Issue: "Port 5000 is already in use"

**Error:**

```
Address already in use
Port 5000 is in use by another program
```

**Solution:**

**Windows:**

```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace <PID> with actual process ID)
taskkill /PID <PID> /F
```

**Alternative - Use different port:**
Edit `backend/server.py`:

```python
if __name__ == '__main__':
    app.run(debug=False, port=5001)  # Change to 5001
```

Then edit `frontend/renderer.js` to update API URL:

```javascript
const API_URL = "http://localhost:5001";
```

---

### Issue: "Backend server won't start"

**Symptoms:**

- Flask app crashes immediately
- "Model not found" error
- Import errors

**Solution:**

```powershell
# 1. Verify virtual environment is activated
.\.venv\Scripts\Activate.ps1

# 2. Check if all packages are installed
pip list

# 3. Verify model file exists
ls backend/DATASETS/runs/train/custom_aerial_detection/weights/best.pt

# 4. Run verification script
cd backend
python verify_installation.py

# 5. Check for detailed error messages
python server.py
```

---

### Issue: "Electron app won't start"

**Solution:**

```powershell
# 1. Verify Node.js is installed
node --version
npm --version

# 2. Reinstall Electron
cd frontend
npm install electron --save-dev

# 3. Clear Electron cache
npm cache clean --force

# 4. Try running directly
npx electron .
```

---

## Camera Issues

### Issue: "Camera not detected"

**Solution:**

1. **Check if camera works in other apps** (Camera app, Zoom, etc.)
2. **Grant camera permissions:**
   - Windows: Settings → Privacy → Camera → Allow apps to access camera
3. **Check if camera is in use:**
   - Close other apps using camera (Zoom, Teams, Skype)
4. **Try different camera index:**
   - Edit frontend code to try camera index 1 or 2 instead of 0

---

### Issue: "Camera feed is black/frozen"

**Solution:**

```javascript
// In renderer.js, try different constraints:
navigator.mediaDevices.getUserMedia({
  video: {
    width: { ideal: 1280 },
    height: { ideal: 720 },
    facingMode: "user",
    deviceId: undefined, // Let browser choose
  },
});
```

---

### Issue: "Permission denied for camera"

**Solution:**

1. Reload the Electron app
2. Check browser console for errors (F12)
3. Grant permissions when prompted
4. On Windows, check Privacy settings
5. Try running as Administrator (not recommended for regular use)

---

## Model Issues

### Issue: "Model file not found"

**Error:**

```
FileNotFoundError: DATASETS/runs/train/custom_aerial_detection/weights/best.pt
```

**Solution:**

**Option 1 - Train the model:**

```powershell
cd backend
python train_model.py
```

**Option 2 - Check file path:**

```powershell
# Verify the exact path
ls DATASETS/runs/train/custom_aerial_detection/weights/

# Model should be named 'best.pt'
```

**Option 3 - Use base model temporarily:**
Edit `server.py`:

```python
# Change from:
model_path = 'DATASETS/runs/train/custom_aerial_detection/weights/best.pt'

# To:
model_path = 'DATASETS/yolo11n.pt'  # Use base model
```

---

### Issue: "Model loads but no detections"

**Possible causes:**

1. Confidence threshold too high
2. Model not trained properly
3. Input image quality issues

**Solution:**

```python
# Lower confidence threshold in server.py
self.confidence_threshold = 0.25  # Try lower value (default is 0.5)

# Or adjust from frontend UI slider
```

---

### Issue: "CUDA out of memory"

**Error:**

```
RuntimeError: CUDA out of memory
```

**Solution:**

```python
# Option 1 - Force CPU mode
import os
os.environ['CUDA_VISIBLE_DEVICES'] = ''

# Option 2 - Reduce batch size
# Option 3 - Use smaller model (yolo11n instead of yolo11m)

# Option 4 - Clear CUDA cache
import torch
torch.cuda.empty_cache()
```

---

## Performance Issues

### Issue: "Detection is very slow"

**Solutions:**

1. **Use GPU acceleration (if available):**

```powershell
# Check if CUDA is available
python -c "import torch; print(torch.cuda.is_available())"

# If False, install CUDA-enabled PyTorch:
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

2. **Use smaller model:**

```python
# In server.py, use nano model (faster but less accurate)
model = YOLO('yolo11n.pt')  # instead of yolo11s.pt or yolo11m.pt
```

3. **Reduce input resolution:**

```javascript
// In renderer.js
video: { width: 640, height: 480 }  // Lower resolution
```

4. **Increase frame skip:**

```javascript
// Process every Nth frame instead of every frame
if (frameCount % 2 === 0) {
  processFrame();
}
```

---

### Issue: "High CPU/Memory usage"

**Solution:**

1. Close other applications
2. Use GPU if available
3. Reduce camera resolution
4. Increase confidence threshold (fewer detections)
5. Add frame skipping logic

---

## Network/API Issues

### Issue: "Cannot connect to backend API"

**Error in console:**

```
Failed to fetch
Network Error
ERR_CONNECTION_REFUSED
```

**Solution:**

1. **Check backend is running:**

```powershell
# You should see this output:
* Running on http://127.0.0.1:5000
```

2. **Check firewall:**

   - Windows Defender may block Flask
   - Allow Python through firewall

3. **Verify API URL:**

```javascript
// In renderer.js
const API_URL = "http://localhost:5000"; // Not 127.0.0.1
```

4. **Test API manually:**

```powershell
# Open browser, go to:
http://localhost:5000/health

# Should return: {"status": "ok"}
```

---

### Issue: "CORS errors"

**Error:**

```
Access to fetch blocked by CORS policy
```

**Solution:**

```python
# In server.py, ensure CORS is enabled:
from flask_cors import CORS
app = Flask(__name__)
CORS(app)  # This should be present
```

---

## General Debugging

### Enable Debug Mode

**Backend (server.py):**

```python
if __name__ == '__main__':
    app.run(debug=True, port=5000)  # Enable debug=True
```

**Frontend (main.js):**

```javascript
// Uncomment this line to see console
this.mainWindow.webContents.openDevTools();
```

---

### Check Logs

**Backend logs:**

- Run `python server.py` in terminal
- All print statements appear here
- Flask errors appear here

**Frontend logs:**

- Press F12 in Electron app
- Check Console tab for JavaScript errors
- Check Network tab for API calls

---

### Run Verification Script

```powershell
cd backend
python verify_installation.py
```

This will check:

- Python version
- All required packages
- CUDA support
- Model files
- Dataset files
- Frontend dependencies

---

## Still Having Issues?

### Checklist:

- [ ] Virtual environment activated (`.venv` in prompt)
- [ ] All dependencies installed (run `verify_installation.py`)
- [ ] Model file exists at correct path
- [ ] Backend server running without errors
- [ ] Webcam connected and working
- [ ] No firewall blocking Flask
- [ ] Correct Python version (3.8-3.11)
- [ ] Correct Node.js version (16+)

### Get More Help:

1. **Check error messages carefully** - They often tell you exactly what's wrong
2. **Google the exact error message**
3. **Check if issue is with frontend or backend**
4. **Try running backend and frontend separately**
5. **Test each component individually**

---

### Clean Reinstall (Last Resort)

```powershell
# 1. Delete virtual environment
rm -rf .venv

# 2. Delete node_modules
cd frontend
rm -rf node_modules package-lock.json

# 3. Recreate virtual environment
cd ..
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 4. Reinstall everything
cd backend
pip install -r requirements.txt

cd ../frontend
npm install

# 5. Verify
cd ../backend
python verify_installation.py
```

---

**Last Updated:** December 2025
