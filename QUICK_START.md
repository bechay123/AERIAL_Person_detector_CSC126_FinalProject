# 🚀 Quick Start Guide

## First Time Setup (One-Time Only)

### 1. Install Python Dependencies

```powershell
# Open PowerShell in project root
cd CSC126-FINALS-PROJECT

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install Python packages
cd backend
pip install -r requirements.txt
```

### 2. Install Node.js Dependencies

```powershell
# Open new PowerShell in project root
cd CSC126-FINALS-PROJECT\frontend

# Install Node packages
npm install
```

---

## Running the Application

### ✅ Method 1: Windows Batch File (Easiest)

```powershell
cd CSC126-FINALS-PROJECT\frontend
.\start.bat
```

### ✅ Method 2: Manual Start (Two Terminals)

**Terminal 1 - Backend:**

```powershell
cd CSC126-FINALS-PROJECT
.\.venv\Scripts\Activate.ps1
cd backend
python server.py
```

**Terminal 2 - Frontend:**

```powershell
cd CSC126-FINALS-PROJECT\frontend
npm start
```

---

## Verification Checklist

Before running, verify:

- ✅ Virtual environment activated (you should see `(.venv)` in terminal)
- ✅ All pip packages installed (`pip list` shows ultralytics, opencv-python, flask, etc.)
- ✅ All npm packages installed (`node_modules` folder exists in frontend)
- ✅ Model file exists at: `backend/DATASETS/runs/train/custom_aerial_detection/weights/best.pt`
- ✅ Webcam connected and working

---

## Expected Output

### Backend Server (Terminal 1)

```
🤖 Detection Server Started
📦 Loaded model from: DATASETS/runs/train/custom_aerial_detection/weights/best.pt
 * Serving Flask app 'server'
 * Running on http://127.0.0.1:5000
```

### Frontend Application (Terminal 2)

- Electron window opens automatically
- Shows "Aerial Person Classification" interface
- Camera feed displays when you click "Start Detection"

---

## Common Issues

### ❌ "Cannot activate virtual environment"

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### ❌ "Module not found: ultralytics"

```powershell
# Make sure virtual environment is activated first!
.\.venv\Scripts\Activate.ps1
cd backend
pip install -r requirements.txt
```

### ❌ "Port 5000 in use"

```powershell
# Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F
```

### ❌ "Model file not found"

- Check if `backend/DATASETS/runs/train/custom_aerial_detection/weights/best.pt` exists
- If missing, you need to train the model first using `train_model.py`

---

## Quick Test

After starting both backend and frontend:

1. Click "Start Detection" button
2. Allow camera access when prompted
3. You should see yourself on the video feed
4. Detection boxes should appear if people are detected

---

## Need Help?

See full [README.md](README.md) for:

- Complete installation instructions
- Detailed troubleshooting
- API documentation
- Project structure
- Development guide
