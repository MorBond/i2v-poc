# Minimal PoC Implementation Plan

## Objective
Validate feasibility: "Can LTX-Video generate acceptable dental videos?"

## Architecture (Simplified)
```
TTS Client → HTTP POST → FastAPI (No Queue) → LTX-Video → Return Video
```

## Implementation Steps

### Day 1: Environment Setup
```powershell
# 1. Create project structure
cd C:\git\i2v-poc

# 2. Install Python 3.10.12
# Download from python.org, install with PATH

# 3. Create virtual environment
python -m venv venv
.\venv\Scripts\Activate

# 4. Install CUDA 12.6
# Download and install from NVIDIA

# 5. Install PyTorch
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# 6. Clone and install q8_kernels
git clone https://github.com/KONAKONA666/q8_kernels.git
cd q8_kernels && pip install -e . && cd ..

# 7. Clone and install LTX-Video
git clone https://github.com/KONAKONA666/LTX-Video.git
cd LTX-Video && pip install -e .[inference-script] && cd ..

# 8. Download models
python scripts/download_models.py
```

### Day 2: Core PoC Implementation

Create `src/poc_server.py`:
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import base64
from PIL import Image
import io
import subprocess
import uuid
import os

app = FastAPI()

class VideoRequest(BaseModel):
    image: str  # base64 PNG
    token: str = "DEMO_TOKEN"

@app.post("/generate-video")
async def generate_video(request: VideoRequest):
    # Validate token
    if request.token != "DEMO_TOKEN":
        raise HTTPException(status_code=401, detail="Invalid token")
    
    # Decode and save image
    img_data = base64.b64decode(request.image)
    image = Image.open(io.BytesIO(img_data))
    
    job_id = str(uuid.uuid4())
    input_path = f"temp/input_{job_id}.png"
    output_path = f"temp/output_{job_id}.mp4"
    
    os.makedirs("temp", exist_ok=True)
    image.save(input_path)
    
    # Run LTX-Video
    prompt = "Keeping eye contact, slight smile then big happy smile..."
    cmd = [
        "python", "LTX-Video/inference.py",
        "--ckpt_dir", "models/ltxvideo_q8",
        "--input_image_path", input_path,
        "--prompt", prompt,
        "--height", "720",
        "--width", "1280",
        "--num_frames", "151",
        "--low_vram",
        "--transformer_type", "q8_kernels"
    ]
    
    # Execute (blocking for PoC)
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        raise HTTPException(status_code=500, detail=f"Video generation failed: {result.stderr}")
    
    # Read and encode video
    with open(output_path, "rb") as f:
        video_base64 = base64.b64encode(f.read()).decode()
    
    # Cleanup
    os.remove(input_path)
    
    return {
        "job_id": job_id,
        "status": "completed",
        "video": video_base64
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
```

### Day 3: Testing

Create `tests/test_client.py`:
```python
import requests
import base64
from PIL import Image

# Load test dental image
with open("test_dental.png", "rb") as f:
    image_base64 = base64.b64encode(f.read()).decode()

# Send request
response = requests.post(
    "http://dk-dtc-eatest:8080/generate-video",
    json={
        "image": image_base64,
        "token": "DEMO_TOKEN"
    }
)

if response.status_code == 200:
    data = response.json()
    # Save video
    video_data = base64.b64decode(data["video"])
    with open("output_test.mp4", "wb") as f:
        f.write(video_data)
    print("Video saved as output_test.mp4")
else:
    print(f"Error: {response.status_code} - {response.text}")
```

## Success Metrics
- [ ] Video generates in < 60 seconds
- [ ] Teeth visible throughout video
- [ ] Natural head movement
- [ ] API responds correctly
- [ ] No crashes or memory issues

## If Successful
→ Implement full architecture with queuing, workers, and production features