"""
Installation Verification Script
Checks if all required dependencies and files are properly installed
"""

import sys
import os
from pathlib import Path

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def check_python_version():
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and 8 <= version.minor <= 11:
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python version should be 3.8 - 3.11")
        return False

def check_packages():
    print_header("Checking Required Packages")
    
    required_packages = {
        'ultralytics': 'YOLOv11 framework',
        'cv2': 'OpenCV (opencv-python)',
        'flask': 'Flask web framework',
        'flask_cors': 'Flask-CORS',
        'numpy': 'NumPy',
        'torch': 'PyTorch',
        'torchvision': 'TorchVision',
        'PIL': 'Pillow',
        'matplotlib': 'Matplotlib',
        'seaborn': 'Seaborn',
        'sklearn': 'Scikit-learn'
    }
    
    all_installed = True
    
    for package, description in required_packages.items():
        try:
            if package == 'cv2':
                import cv2
            elif package == 'PIL':
                import PIL
            elif package == 'sklearn':
                import sklearn
            else:
                __import__(package)
            
            # Get version if available
            try:
                if package == 'cv2':
                    import cv2
                    version = cv2.__version__
                elif package == 'PIL':
                    import PIL
                    version = PIL.__version__
                elif package == 'sklearn':
                    import sklearn
                    version = sklearn.__version__
                else:
                    mod = __import__(package)
                    version = getattr(mod, '__version__', 'unknown')
                
                print(f"✅ {description:30} (v{version})")
            except:
                print(f"✅ {description:30} (installed)")
                
        except ImportError:
            print(f"❌ {description:30} (NOT INSTALLED)")
            all_installed = False
    
    return all_installed

def check_cuda():
    print_header("Checking GPU/CUDA Support")
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✅ CUDA is available")
            print(f"   GPU: {torch.cuda.get_device_name(0)}")
            print(f"   CUDA Version: {torch.version.cuda}")
            print(f"   Number of GPUs: {torch.cuda.device_count()}")
        else:
            print("⚠️  CUDA not available (CPU mode)")
            print("   GPU acceleration disabled - inference will be slower")
    except Exception as e:
        print(f"❌ Error checking CUDA: {e}")

def check_model_files():
    print_header("Checking Model Files")
    
    model_path = Path("DATASETS/runs/train/custom_aerial_detection/weights/best.pt")
    
    if model_path.exists():
        size_mb = model_path.stat().st_size / (1024 * 1024)
        print(f"✅ Trained model found: {model_path}")
        print(f"   Size: {size_mb:.2f} MB")
        return True
    else:
        print(f"❌ Trained model NOT found at: {model_path}")
        print("   You need to train the model first using train_model.py")
        return False

def check_dataset():
    print_header("Checking Dataset Files")
    
    dataset_yaml = Path("DATASETS/dataset.yaml")
    
    if dataset_yaml.exists():
        print(f"✅ Dataset configuration found: {dataset_yaml}")
    else:
        print(f"❌ Dataset configuration NOT found: {dataset_yaml}")
        return False
    
    # Check dataset folders
    folders = {
        'train/images': 'Training images',
        'train/labels': 'Training labels',
        'val/images': 'Validation images',
        'val/labels': 'Validation labels',
        'test/images': 'Test images',
        'test/labels': 'Test labels'
    }
    
    all_present = True
    for folder, description in folders.items():
        folder_path = Path(f"DATASETS/{folder}")
        if folder_path.exists():
            file_count = len(list(folder_path.glob("*")))
            print(f"✅ {description:25} ({file_count} files)")
        else:
            print(f"❌ {description:25} (NOT FOUND)")
            all_present = False
    
    return all_present

def check_frontend():
    print_header("Checking Frontend Dependencies")
    
    package_json = Path("../frontend/package.json")
    node_modules = Path("../frontend/node_modules")
    
    if package_json.exists():
        print(f"✅ package.json found")
    else:
        print(f"❌ package.json NOT found")
        return False
    
    if node_modules.exists():
        print(f"✅ node_modules folder exists")
        print("   Run 'npm list' in frontend folder to see installed packages")
        return True
    else:
        print(f"❌ node_modules NOT found")
        print("   Run 'npm install' in frontend folder")
        return False

def main():
    print("\n" + "🔍 INSTALLATION VERIFICATION SCRIPT 🔍".center(60))
    print("This script checks if your environment is properly set up\n")
    
    # Change to backend directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    results = []
    
    # Run all checks
    results.append(("Python Version", check_python_version()))
    results.append(("Python Packages", check_packages()))
    results.append(("CUDA Support", True))  # Non-critical
    check_cuda()
    results.append(("Model Files", check_model_files()))
    results.append(("Dataset Files", check_dataset()))
    results.append(("Frontend Dependencies", check_frontend()))
    
    # Summary
    print_header("VERIFICATION SUMMARY")
    
    all_passed = True
    for name, passed in results:
        if passed:
            print(f"✅ {name}")
        else:
            print(f"❌ {name}")
            all_passed = False
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 ALL CHECKS PASSED! You're ready to run the application!")
        print("\nTo start the application:")
        print("  1. Navigate to frontend folder: cd ../frontend")
        print("  2. Run: start.bat (Windows) or npm start")
    else:
        print("⚠️  SOME CHECKS FAILED. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  • Missing packages: pip install -r requirements.txt")
        print("  • Missing frontend deps: cd ../frontend && npm install")
        print("  • Missing model: python train_model.py")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
