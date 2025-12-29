# 🚀 INSTALLATION & SETUP GUIDE

## ⚡ Quick Installation (5 Minutes)

### Prerequisites

Before starting, ensure you have:

- ✅ Python 3.8 - 3.11 installed ([Download Python](https://www.python.org/downloads/))
- ✅ Node.js 16+ installed ([Download Node.js](https://nodejs.org/))
- ✅ Webcam connected to your computer

---

## 📥 Step-by-Step Installation

### Step 1: Activate Virtual Environment

Open **PowerShell** in the project root folder and run:

```powershell
# Navigate to project folder
cd C:\Users\berme\OneDrive\Desktop\CSC126-FINALS-PROJECT

# Activate virtual environment
.\.venv\Scripts\Activate.ps1
```

**If you get an error about execution policy:**

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Then try activating again
.\.venv\Scripts\Activate.ps1
```

You should see `(.venv)` appear in your terminal prompt.

---

### Step 2: Install Python Dependencies

```powershell
# Navigate to backend folder
cd backend

# Upgrade pip (recommended)
python -m pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

**This will install:**

- ultralytics (YOLOv11)
- opencv-python (Computer Vision)
- flask & flask-cors (Web Server)
- numpy, Pillow (Data Processing)
- torch, torchvision (Deep Learning)
- matplotlib, seaborn, scikit-learn (Visualization & ML)

**Installation takes 3-5 minutes** depending on your internet speed.

---

### Step 3: Install Node.js Dependencies

Open a **new PowerShell window** (keep the first one running):

```powershell
# Navigate to frontend folder
cd C:\Users\berme\OneDrive\Desktop\CSC126-FINALS-PROJECT\frontend

# Install Node packages
npm install
```

**This will install:**

- electron (Desktop Application Framework)
- axios (HTTP Client)
- concurrently (Process Manager)

**Installation takes 1-2 minutes**.

---

### Step 4: Verify Installation

Go back to your first PowerShell window (with virtual environment activated):

```powershell
cd C:\Users\berme\OneDrive\Desktop\CSC126-FINALS-PROJECT\backend

# Run verification script
python verify_installation.py
```

**You should see:**

```
✅ Python Version
✅ Python Packages
✅ Model Files
✅ Dataset Files
✅ Frontend Dependencies
```

If you see ❌ for any item, refer to the [TROUBLESHOOTING.md](TROUBLESHOOTING.md) file.

---

## 🎮 Running the Application

### Method 1: Using Batch File (Easiest - Windows Only)

```powershell
cd C:\Users\berme\OneDrive\Desktop\CSC126-FINALS-PROJECT\frontend
.\start.bat
```

This will automatically:

1. Start the Python backend server
2. Launch the Electron desktop application

---

### Method 2: Manual Start (Works on All OS)

You need **TWO terminal windows**:

**Terminal 1 - Backend Server:**

```powershell
cd C:\Users\berme\OneDrive\Desktop\CSC126-FINALS-PROJECT
.\.venv\Scripts\Activate.ps1
cd backend
python server.py
```

**Wait until you see:**

```
🤖 Detection Server Started
📦 Loaded model from: DATASETS/runs/train/custom_aerial_detection/weights/best.pt
 * Running on http://127.0.0.1:5000
```

**Terminal 2 - Frontend Application:**

```powershell
cd C:\Users\berme\OneDrive\Desktop\CSC126-FINALS-PROJECT\frontend
npm start
```

The Electron app window will open automatically.

---

## ✅ Using the Application

1. **Click "Start Detection"** button
2. **Allow camera access** when browser prompts you
3. **Video feed appears** with your webcam
4. **Detection boxes will appear** around detected persons:
   - 🟢 Green box = Civilian detected
   - 🔴 Red box = Soldier detected
5. **Adjust confidence threshold** using the slider (0.1 - 1.0)
6. **Click "Stop Detection"** when finished

---

## 📋 Complete Dependency List

### Python Dependencies (11 packages)

| Package       | Purpose             | Version |
| ------------- | ------------------- | ------- |
| ultralytics   | YOLOv11 framework   | ≥8.0.0  |
| opencv-python | Computer vision     | ≥4.8.0  |
| flask         | Web server          | ≥2.3.0  |
| flask-cors    | CORS support        | ≥4.0.0  |
| numpy         | Numerical computing | ≥1.24.0 |
| torch         | Deep learning       | ≥2.0.0  |
| torchvision   | Vision utilities    | ≥0.15.0 |
| Pillow        | Image processing    | ≥10.0.0 |
| matplotlib    | Data visualization  | ≥3.7.0  |
| seaborn       | Statistical plots   | ≥0.12.0 |
| scikit-learn  | ML utilities        | ≥1.3.0  |

### Node.js Dependencies (3 packages)

| Package      | Purpose           | Version |
| ------------ | ----------------- | ------- |
| electron     | Desktop framework | ^39.2.4 |
| axios        | HTTP client       | ^1.4.0  |
| concurrently | Process manager   | ^7.6.0  |

---

## 🔧 Common Installation Issues

### Issue: "pip install takes too long"

**Solution:**

```powershell
# Use a faster mirror
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

### Issue: "torch/torchvision installation fails"

**Solution:**

```powershell
# Install PyTorch separately first
pip install torch torchvision

# Then install the rest
pip install -r requirements.txt
```

---

### Issue: "npm install fails on Electron"

**Solution:**

```powershell
# Clear cache and reinstall
npm cache clean --force
rm -rf node_modules
npm install --legacy-peer-deps
```

---

### Issue: "Virtual environment not activated"

**Check:** You should see `(.venv)` in your terminal prompt

**If not:**

```powershell
# Make sure you're in the project root
cd C:\Users\berme\OneDrive\Desktop\CSC126-FINALS-PROJECT

# Activate it
.\.venv\Scripts\Activate.ps1
```

---

## 📁 What Gets Installed

### Total Disk Space Required: ~3-5 GB

- Python packages in `.venv` folder: ~2-3 GB
- Node modules in `frontend/node_modules`: ~500 MB
- Model weights: ~6 MB
- Dataset (already included): ~200 MB

---

## 🧪 Test Your Installation

After installation, test each component:

### 1. Test Python Environment

```powershell
cd backend
python -c "import ultralytics, cv2, flask, torch; print('✅ All imports successful!')"
```

### 2. Test Backend Server

```powershell
cd backend
python server.py
# Should see "🤖 Detection Server Started"
# Press Ctrl+C to stop
```

### 3. Test Frontend

```powershell
cd frontend
npm start
# Electron window should open
```

### 4. Test Full Integration

1. Start backend: `python backend/server.py`
2. Start frontend: `npm start` (in frontend folder)
3. Click "Start Detection" in the app
4. Camera should show your face

---

## 📚 Additional Resources

- **Full Documentation:** [README.md](README.md)
- **Quick Start Guide:** [QUICK_START.md](QUICK_START.md)
- **Troubleshooting:** [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- **Submission Checklist:** [SUBMISSION_CHECKLIST.md](SUBMISSION_CHECKLIST.md)

---

## 🆘 Need Help?

1. **First:** Run `python backend/verify_installation.py` to diagnose issues
2. **Second:** Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for solutions
3. **Third:** Read error messages carefully - they usually tell you what's wrong

---

## ✅ Installation Complete!

If all steps completed successfully, you're ready to use the application!

**To run the app:**

```powershell
cd frontend
.\start.bat
```

**Enjoy your Aerial Person Classification System! 🚁**

---

_Last updated: December 29, 2025_
