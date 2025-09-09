#!/usr/bin/env python3
"""
Minimal PoC server for I2V-POC
Single-threaded, blocking implementation for feasibility testing
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import base64
from PIL import Image
import io
import subprocess
import uuid
import os
import json
import time
from datetime import datetime

app = FastAPI(title="I2V-POC API", version="0.1.0")

# Default prompt for dental videos
DEFAULT_PROMPT = """Keeping eye contact, slight smile then big happy smile then almost closed mouth 
while turning head a bit to the left, then smile again, subtle laugh while looking briefly 
to the right then back at camera while turning head slightly to the right then tilting 
slightly upwards, big smile facing front and looking straight ahead slight smile."""

class VideoRequest(BaseModel):
    image: str  # base64 PNG
    token: str = "DEMO_TOKEN"
    prompt: str = DEFAULT_PROMPT

class VideoResponse(BaseModel):
    job_id: str
    status: str
    video: str  # base64 encoded video
    generation_time: float
    message: str

@app.get("/")
async def root():
    return {
        "service": "I2V-POC",
        "version": "0.1.0",
        "status": "ready",
        "endpoints": {
            "generate": "/generate-video",
            "health": "/health"
        }
    }

@app.get("/health")
async def health_check():
    # Check if models exist
    models_exist = os.path.exists("models/ltxvideo_q8/transformer")
    
    # Check GPU availability
    try:
        import torch
        gpu_available = torch.cuda.is_available()
        gpu_name = torch.cuda.get_device_name(0) if gpu_available else "None"
    except:
        gpu_available = False
        gpu_name = "Error checking GPU"
    
    return {
        "status": "healthy" if models_exist and gpu_available else "degraded",
        "timestamp": datetime.utcnow().isoformat(),
        "checks": {
            "models_loaded": models_exist,
            "gpu_available": gpu_available,
            "gpu_name": gpu_name
        }
    }

@app.post("/generate-video", response_model=VideoResponse)
async def generate_video(request: VideoRequest):
    start_time = time.time()
    
    # Validate token
    if request.token != "DEMO_TOKEN":
        raise HTTPException(status_code=401, detail="Invalid token")
    
    # Create temp directory if not exists
    os.makedirs("temp", exist_ok=True)
    
    # Generate unique job ID
    job_id = str(uuid.uuid4())
    
    try:
        # Decode and save input image
        img_data = base64.b64decode(request.image)
        image = Image.open(io.BytesIO(img_data))
        
        # Validate image
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        input_path = f"temp/input_{job_id}.png"
        image.save(input_path)
        
        print(f"[{job_id}] Processing image: {image.size}")
        
        # Prepare LTX-Video command
        model_path = os.path.abspath("models/ltxvideo_q8")
        output_path = f"output_{job_id}.mp4"
        
        cmd = [
            "python", "LTX-Video/inference.py",
            "--ckpt_dir", model_path,
            "--input_image_path", os.path.abspath(input_path),
            "--prompt", request.prompt,
            "--height", "720",
            "--width", "1280",
            "--num_frames", "151",  # 5 seconds at 30fps + 1
            "--seed", "42",
            "--low_vram",
            "--transformer_type", "q8_kernels"
        ]
        
        print(f"[{job_id}] Running LTX-Video...")
        
        # Execute LTX-Video (blocking)
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True,
            cwd=os.getcwd()
        )
        
        if result.returncode != 0:
            print(f"[{job_id}] Error: {result.stderr}")
            raise HTTPException(
                status_code=500, 
                detail=f"Video generation failed: {result.stderr[:500]}..."
            )
        
        # Find the output video (LTX-Video saves in its directory)
        ltx_output_path = f"LTX-Video/{output_path}"
        if not os.path.exists(ltx_output_path):
            raise HTTPException(
                status_code=500,
                detail="Video file not found after generation"
            )
        
        # Read and encode video
        with open(ltx_output_path, "rb") as f:
            video_base64 = base64.b64encode(f.read()).decode()
        
        # Clean up
        os.remove(input_path)
        os.remove(ltx_output_path)
        
        generation_time = time.time() - start_time
        print(f"[{job_id}] Completed in {generation_time:.2f} seconds")
        
        return VideoResponse(
            job_id=job_id,
            status="completed",
            video=video_base64,
            generation_time=generation_time,
            message=f"Video generated successfully in {generation_time:.2f} seconds"
        )
        
    except Exception as e:
        # Clean up on error
        if os.path.exists(f"temp/input_{job_id}.png"):
            os.remove(f"temp/input_{job_id}.png")
        
        print(f"[{job_id}] Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print("Starting I2V-POC server...")
    print("API will be available at: http://0.0.0.0:8080")
    print("Documentation at: http://0.0.0.0:8080/docs")
    uvicorn.run(app, host="0.0.0.0", port=8080)