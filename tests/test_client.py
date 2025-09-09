#!/usr/bin/env python3
"""
Test client for I2V-POC API
"""

import requests
import base64
import json
import sys
import os
from datetime import datetime

API_URL = "http://localhost:8080"  # Change to dk-dtc-eatest when testing remotely

def test_health():
    """Test the health endpoint"""
    print("🏥 Testing health endpoint...")
    response = requests.get(f"{API_URL}/health")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Health check passed: {json.dumps(data, indent=2)}")
        return True
    else:
        print(f"❌ Health check failed: {response.status_code}")
        return False

def test_video_generation(image_path):
    """Test video generation with a sample image"""
    print(f"\n🎬 Testing video generation with: {image_path}")
    
    # Check if image exists
    if not os.path.exists(image_path):
        print(f"❌ Image not found: {image_path}")
        return False
    
    # Load and encode image
    with open(image_path, "rb") as f:
        image_base64 = base64.b64encode(f.read()).decode()
    
    print(f"📤 Sending request to {API_URL}/generate-video...")
    
    # Prepare request
    request_data = {
        "image": image_base64,
        "token": "DEMO_TOKEN"
    }
    
    # Send request
    start_time = datetime.now()
    try:
        response = requests.post(
            f"{API_URL}/generate-video",
            json=request_data,
            timeout=300  # 5 minute timeout
        )
    except requests.exceptions.Timeout:
        print("❌ Request timed out after 5 minutes")
        return False
    except Exception as e:
        print(f"❌ Request failed: {e}")
        return False
    
    elapsed = (datetime.now() - start_time).total_seconds()
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Video generated successfully!")
        print(f"   Job ID: {data['job_id']}")
        print(f"   Generation time: {data['generation_time']:.2f} seconds")
        print(f"   Total request time: {elapsed:.2f} seconds")
        
        # Save video
        video_data = base64.b64decode(data['video'])
        output_filename = f"test_output_{data['job_id'][:8]}.mp4"
        with open(output_filename, "wb") as f:
            f.write(video_data)
        
        print(f"💾 Video saved as: {output_filename}")
        print(f"   Size: {len(video_data) / 1024 / 1024:.2f} MB")
        return True
    else:
        print(f"❌ Video generation failed: {response.status_code}")
        print(f"   Error: {response.text}")
        return False

def main():
    """Main test function"""
    print("🧪 I2V-POC Test Client")
    print("=" * 50)
    
    # Test arguments
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    else:
        image_path = "test_dental.png"
        print(f"ℹ️  No image specified, using default: {image_path}")
        print("   Usage: python test_client.py <image_path>")
    
    # Run tests
    health_ok = test_health()
    
    if health_ok:
        video_ok = test_video_generation(image_path)
        
        if video_ok:
            print("\n✅ All tests passed!")
        else:
            print("\n❌ Video generation test failed")
    else:
        print("\n❌ Health check failed - server may not be running")

if __name__ == "__main__":
    main()