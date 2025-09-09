#!/usr/bin/env python3
"""
Install dependencies for I2V-POC
Run this after activating the virtual environment
"""

import subprocess
import sys
import os
import torch

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"\n📦 {description}...")
    try:
        subprocess.run(cmd, check=True, shell=True)
        print(f"✅ {description} - Success")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed")
        print(f"   Error: {e}")
        return False

def main():
    print("🚀 Starting I2V-POC dependency installation")
    
    # Check if in virtual environment
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("❌ ERROR: Not in a virtual environment!")
        print("   Please run: .\\venv\\Scripts\\Activate.ps1")
        sys.exit(1)
    
    # Install PyTorch with CUDA
    print("\n1️⃣ Installing PyTorch with CUDA support...")
    run_command(
        "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121",
        "PyTorch with CUDA 12.1"
    )
    
    # Verify CUDA
    print("\n🔍 Verifying CUDA availability...")
    if torch.cuda.is_available():
        print(f"✅ CUDA is available!")
        print(f"   Device: {torch.cuda.get_device_name(0)}")
        print(f"   CUDA Version: {torch.version.cuda}")
    else:
        print("❌ CUDA not available - GPU acceleration won't work!")
    
    # Install FastAPI and dependencies
    print("\n2️⃣ Installing API dependencies...")
    run_command("pip install fastapi uvicorn[standard] pydantic pillow", "FastAPI and utilities")
    
    # Clone and install q8_kernels
    print("\n3️⃣ Installing q8_kernels...")
    if not os.path.exists("q8_kernels"):
        run_command("git clone https://github.com/KONAKONA666/q8_kernels.git", "Clone q8_kernels")
    
    os.chdir("q8_kernels")
    run_command("pip install -e .", "Install q8_kernels")
    os.chdir("..")
    
    # Clone and install LTX-Video
    print("\n4️⃣ Installing LTX-Video...")
    if not os.path.exists("LTX-Video"):
        run_command("git clone https://github.com/KONAKONA666/LTX-Video.git", "Clone LTX-Video")
    
    os.chdir("LTX-Video")
    run_command("pip install -e .[inference-script]", "Install LTX-Video")
    os.chdir("..")
    
    # Install additional dependencies
    print("\n5️⃣ Installing additional dependencies...")
    run_command("pip install huggingface_hub requests", "Hugging Face Hub and requests")
    
    # Create download script reminder
    print("\n✨ Installation completed!")
    print("\n📥 Next step: Download the AI models")
    print("   Run: python scripts\\download_models.py")
    
    # Save requirements.txt
    print("\n💾 Generating requirements.txt...")
    subprocess.run("pip freeze > requirements.txt", shell=True)
    print("✅ requirements.txt created")

if __name__ == "__main__":
    main()