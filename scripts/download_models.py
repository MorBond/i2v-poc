#!/usr/bin/env python3
"""
Download LTX-Video models from Hugging Face
This will download approximately 10-15GB of model files
"""

from huggingface_hub import snapshot_download
import os
import sys

def download_models():
    """Download required models from Hugging Face"""
    
    print("🤗 LTX-Video Model Downloader")
    print("=" * 50)
    print("This will download approximately 10-15GB of data")
    print("Make sure you have a stable internet connection")
    print("=" * 50)
    
    # Create models directory
    model_base_path = os.path.join(os.getcwd(), "models")
    os.makedirs(model_base_path, exist_ok=True)
    
    # Download LTX-Video Q8 (quantized model)
    print("\n1️⃣ Downloading LTX-Video Q8 (quantized model)...")
    q8_path = os.path.join(model_base_path, "ltxvideo_q8")
    
    try:
        snapshot_download(
            "konakona/ltxvideo_q8",
            local_dir=q8_path,
            local_dir_use_symlinks=False,
            repo_type='model',
            resume_download=True
        )
        print("✅ LTX-Video Q8 downloaded successfully!")
    except Exception as e:
        print(f"❌ Error downloading LTX-Video Q8: {e}")
        sys.exit(1)
    
    # Download text encoder and VAE from original model
    print("\n2️⃣ Downloading text encoder and VAE...")
    original_path = os.path.join(model_base_path, "ltx-original")
    
    try:
        snapshot_download(
            "Lightricks/LTX-Video",
            local_dir=original_path,
            local_dir_use_symlinks=False,
            allow_patterns=["text_encoder/*", "vae/*", "tokenizer/*", "scheduler/*"],
            resume_download=True
        )
        print("✅ Text encoder and VAE downloaded successfully!")
    except Exception as e:
        print(f"❌ Error downloading text encoder/VAE: {e}")
        sys.exit(1)
    
    # Verify downloads
    print("\n🔍 Verifying downloaded files...")
    
    required_dirs = [
        os.path.join(q8_path, "transformer"),
        os.path.join(original_path, "text_encoder"),
        os.path.join(original_path, "vae")
    ]
    
    all_good = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ Found: {dir_path}")
        else:
            print(f"❌ Missing: {dir_path}")
            all_good = False
    
    if all_good:
        print("\n🎉 All models downloaded successfully!")
        print("\n📝 Model paths:")
        print(f"   Q8 Model: {q8_path}")
        print(f"   Text/VAE: {original_path}")
        
        # Create a test script
        create_test_script()
    else:
        print("\n❌ Some models are missing. Please check the errors above.")

def create_test_script():
    """Create a simple test script"""
    
    test_script = '''#!/usr/bin/env python3
"""Quick test of LTX-Video installation"""

import os
import sys

# Test basic inference
model_path = os.path.join(os.getcwd(), "models", "ltxvideo_q8")
prompt = "A woman with a gentle smile looking at the camera"

cmd = f"""cd LTX-Video && python inference.py ^
--ckpt_dir "{model_path}" ^
--prompt "{prompt}" ^
--height 480 ^
--width 640 ^
--num_frames 121 ^
--seed 42 ^
--low_vram ^
--transformer_type q8_kernels
"""

print("Running test inference...")
print(f"Command: {cmd}")
os.system(cmd.replace("^", "\\\\"))
'''
    
    os.makedirs("scripts", exist_ok=True)
    with open("scripts/test_ltx_video.py", "w") as f:
        f.write(test_script)
    
    print("\n📄 Created test script: scripts/test_ltx_video.py")
    print("   Run it to test the installation!")

if __name__ == "__main__":
    download_models()