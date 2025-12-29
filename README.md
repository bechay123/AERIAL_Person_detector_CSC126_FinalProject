# Aerial Person Classification System

A real-time object detection system using YOLOv11 for identifying and classifying persons (civilian vs soldier) from aerial/drone footage using an Electron desktop application.

## 📋 Project Overview

This project implements a complete end-to-end machine learning solution for aerial person detection and classification:

- **Backend**: Python-based Flask API server with YOLO model inference
- **Frontend**: Electron desktop application for real-time camera processing
- **Model**: YOLOv11 trained on custom aerial/drone datasets
- **Classes**: Civilian and Soldier detection

## 🎯 Features

- ✅ Real-time webcam detection and classification
- ✅ Custom-trained YOLOv11 model on aerial datasets
- ✅ Desktop application with modern UI
- ✅ Confidence threshold adjustment
- ✅ Bounding box visualization
- ✅ Model performance metrics and evaluation

---

## 🛠️ System Requirements

### Hardware Requirements

- **CPU**: Intel Core i5 or AMD Ryzen 5 (minimum)
- **RAM**: 8GB minimum (16GB recommended)
- **GPU**: CUDA-compatible GPU recommended for faster inference (optional)
- **Storage**: At least 5GB free space
- **Webcam**: Required for real-time detection

### Software Requirements

- **Operating System**: Windows 10/11, macOS, or Linux
- **Python**: 3.8 - 3.11 (3.10 recommended)
- **Node.js**: 16.x or higher
- **npm**: 8.x or higher
- **Git**: For cloning the repository

---

## 📦 Installation Instructions

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd CSC126-FINALS-PROJECT
```

### Step 2: Set Up Python Virtual Environment

**On Windows (PowerShell):**

```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# If you get execution policy error, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**On macOS/Linux:**

```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate
```

### Step 3: Install Python Dependencies

```bash
# Navigate to backend folder
cd backend

# Install all required packages
pip install --upgrade pip
pip install -r requirements.txt
```

#### Python Dependencies (requirements.txt)

```
ultralytics          # YOLOv11 framework
opencv-python        # Computer vision and image processing
flask                # Web server framework
flask-cors           # Cross-Origin Resource Sharing support
numpy                # Numerical computing
torch                # PyTorch deep learning framework
torchvision          # PyTorch vision utilities
Pillow               # Image processing library
matplotlib           # Data visualization
seaborn              # Statistical data visualization
scikit-learn         # Machine learning utilities
```

### Step 4: Install Node.js Dependencies

```bash
# Navigate to frontend folder
cd ../frontend

# Install Node packages
npm install
```

#### Node.js Dependencies (package.json)

```json
{
  "dependencies": {
    "axios": "^1.4.0" // HTTP client for API calls
  },
  "devDependencies": {
    "electron": "^39.2.4", // Desktop application framework
    "concurrently": "^7.6.0" // Run multiple commands concurrently
  }
}
```

### Step 5: Verify Model Files

Ensure the trained model exists at:

```
backend/DATASETS/runs/train/custom_aerial_detection/weights/best.pt
```

If the model file is missing, you'll need to either:

1. Train the model using `backend/train_model.py`
2. Download the pre-trained model (if provided)

---

## 🚀 Running the Application

### Option 1: Run Everything with One Command (Recommended)

**From the frontend folder:**

**On Windows:**

```bash
cd frontend
start.bat
```

**On macOS/Linux:**

```bash
cd frontend
npm start
```

### Option 2: Run Backend and Frontend Separately

**Terminal 1 - Backend Server:**

```bash
# Activate virtual environment first!
cd backend
python server.py
```

You should see:

```
🤖 Detection Server Started
📦 Loaded model from: DATASETS/runs/train/custom_aerial_detection/weights/best.pt
* Running on http://127.0.0.1:5000
```

**Terminal 2 - Frontend Application:**

```bash
cd frontend
npm start
```

The Electron app window will open automatically.

---

## 📂 Project Structure

```
CSC126-FINALS-PROJECT/
│
├── backend/                                    # Python backend
│   ├── server.py                              # Flask API server
│   ├── real_time_detector.py                 # Real-time detection class
│   ├── train_model.py                         # Model training script
│   ├── evaluate_model.py                      # Model evaluation script
│   ├── requirements.txt                       # Python dependencies
│   ├── training_metrics.json                  # Training performance metrics
│   │
│   └── DATASETS/                              # Dataset and model files
│       ├── dataset.yaml                       # Dataset configuration
│       ├── yolo11n.pt                        # Base YOLO model
│       ├── train/                            # Training images & labels
│       ├── val/                              # Validation images & labels
│       ├── test/                             # Test images & labels
│       └── runs/train/custom_aerial_detection/
│           └── weights/
│               └── best.pt                    # Trained model weights
│
├── frontend/                                  # Electron frontend
│   ├── main.js                               # Electron main process
│   ├── renderer.js                           # Renderer process (UI logic)
│   ├── index.html                            # Main HTML page
│   ├── package.json                          # Node dependencies
│   └── start.bat                             # Windows startup script
│
├── .venv/                                    # Python virtual environment
│
└── README.md                                 # This file
```

---

## 🎮 Usage Guide

### Using the Application

1. **Launch the Application** - Follow the running instructions above
2. **Start Detection** - Click "Start Detection" button
3. **Allow Camera Access** - Grant permission when prompted
4. **View Results** - Real-time detection boxes will appear on the video feed
   - 🟢 Green box: Civilian detected
   - 🔴 Red box: Soldier detected
5. **Adjust Settings** - Use the confidence threshold slider to adjust sensitivity
6. **Stop Detection** - Click "Stop Detection" when finished

### API Endpoints

The backend server provides the following endpoints:

- `POST /detect` - Process a single frame for detection

  - Request: `{ "frame": "<base64-encoded-image>" }`
  - Response: `{ "detections": [...], "count": {...} }`

- `POST /update_confidence` - Update confidence threshold

  - Request: `{ "confidence": 0.5 }`
  - Response: `{ "success": true, "confidence": 0.5 }`

- `GET /health` - Check server status
  - Response: `{ "status": "ok" }`

---

## 🧪 Testing and Evaluation

### Evaluate the Model

```bash
cd backend
python evaluate_model.py
```

This will generate:

- Confusion matrix
- Precision-Recall curves
- Performance metrics
- Validation results

### Training Metrics

View `backend/training_metrics.json` for detailed training statistics:

- mAP (mean Average Precision)
- Precision and Recall
- Loss values
- Training time

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 1. **"Module not found" errors**

```bash
# Make sure virtual environment is activated
.\.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate     # macOS/Linux

# Reinstall dependencies
pip install -r backend/requirements.txt
```

#### 2. **"Camera not found" error**

- Ensure webcam is connected and not used by another application
- Grant camera permissions to the application
- Try different camera index in settings

#### 3. **"Model file not found" error**

- Verify the model path: `backend/DATASETS/runs/train/custom_aerial_detection/weights/best.pt`
- Retrain the model if necessary: `python backend/train_model.py`

#### 4. **Port 5000 already in use**

```bash
# Kill the process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:5000 | xargs kill -9
```

#### 5. **Electron app not starting**

```bash
cd frontend
rm -rf node_modules package-lock.json  # Delete and reinstall
npm install
npm start
```

#### 6. **CUDA/GPU not detected**

```bash
# Verify CUDA installation
python -c "import torch; print(torch.cuda.is_available())"

# If False, reinstall PyTorch with CUDA support
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

---

## 📊 Model Information

### Dataset

- **Source**: Roboflow Universe
  - [Human Drone Shots Dataset](https://universe.roboflow.com/carlapit/human-drone-shots)
  - [UAV Person Dataset](https://universe.roboflow.com/militarypersons/uav-person-3)
- **Classes**: 2 (Civilian, Soldier)
- **Format**: YOLO format (annotations in .txt files)
- **Split**: Train/Validation/Test

### Model Architecture

- **Framework**: YOLOv11n (Nano version)
- **Input Size**: 640x640 pixels
- **Base Model**: `yolo11n.pt`
- **Output**: Bounding boxes + class predictions + confidence scores

### Training Configuration

- **Epochs**: Configurable (default: 50-100)
- **Batch Size**: Depends on GPU memory
- **Optimizer**: Adam/SGD
- **Augmentation**: Random flip, rotation, scaling

---

## 🔧 Configuration

### Backend Configuration (server.py)

```python
# Default model path
model_path = 'DATASETS/runs/train/custom_aerial_detection/weights/best.pt'

# Default confidence threshold
confidence_threshold = 0.5

# Server port
port = 5000
```

### Frontend Configuration (main.js)

```javascript
// Backend API URL
const API_URL = "http://localhost:5000";

// Window dimensions
width: 1400;
height: 900;
```

---

## 📝 Development Notes

### For Developers

**Training a New Model:**

```bash
cd backend
python train_model.py
```

**Evaluating Model Performance:**

```bash
cd backend
python evaluate_model.py
```

**Adding New Classes:**

1. Update `backend/DATASETS/dataset.yaml`
2. Retrain the model with new labeled data
3. Update frontend UI to display new classes

---

## 📄 License

This project uses datasets licensed under CC BY 4.0. Please refer to individual dataset sources for specific licensing terms.

---

## 👥 Contributors

CSC126 Finals Project Team

---

## 📞 Support

If you encounter any issues or have questions:

1. Check the **Troubleshooting** section above
2. Review error messages in the console
3. Verify all dependencies are installed correctly
4. Ensure virtual environment is activated

---

## ✅ Pre-Launch Checklist

Before running the application, ensure:

- [ ] Python 3.8+ is installed
- [ ] Node.js 16+ is installed
- [ ] Virtual environment is created and activated
- [ ] All Python dependencies are installed (`pip list` to verify)
- [ ] All Node dependencies are installed (`npm list` to verify)
- [ ] Model file exists at correct path
- [ ] Webcam is connected and working
- [ ] No other application is using port 5000
- [ ] Camera permissions are granted

---

## 🎓 Academic Context

This project was developed as part of CSC126 course requirements, demonstrating:

- Machine learning model training and deployment
- Full-stack application development
- Computer vision implementation
- Real-time inference systems
- Desktop application development with Electron

---

**Last Updated**: December 2025
