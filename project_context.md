# I2V-POC Project Context

## Project Overview
AI Image-to-Video Prototype for 3Shape - Converting dental profile photos to subtle head-movement videos while maintaining teeth visibility.

## Key Personnel
- **Product Manager**: Human (3Shape)
- **Project Manager/R&D**: Claude (Anthropic)
- **Company**: Two-person AI automation company
- **Client**: 3Shape

## Current Status
- **Date Started**: September 2025
- **Phase**: Proof of Concept (PoC)
- **Location**: dk-dtc-eatest server on 3Shape network

## Technical Stack
- **AI Model**: LTX-Video Q8 (Quantized version)
- **GPU**: NVIDIA RTX 5060 Ti 16GB
- **OS**: Windows 11
- **CPU**: Intel i7 10th Gen
- **RAM**: 64GB
- **API Framework**: FastAPI (Python)
- **Python Version**: 3.10.12
- **CUDA Version**: 12.6
- **PyTorch**: >= 2.5.1

## Core Requirements
1. **Input**: PNG image (base64 encoded) of smiling face with visible teeth
2. **Output**: 5-second MP4 video (720p, 30fps, H.264)
3. **API**: REST API accessible from 3Shape intranet
4. **Prompt**: "Keeping eye contact, slight smile then big happy smile then almost closed mouth while turning head a bit to the left, then smile again, subtle laugh while looking briefly to the right then back at camera while turning head slightly to the right then tilting slightly upwards, big smile facing front and looking straight ahead slight smile."

## Network Architecture
- **Internal**: Direct access on 3Shape intranet
- **External**: Must work on customer PCs behind NAT/firewalls
- **Authentication**: Static token for PoC phase

## Performance Estimates
- Expected generation time: 20-35 seconds per video
- Based on LTX-Video Q8 benchmarks showing ~60s for 720x480x121 frames on RTX 4060

## PoC Success Criteria
- ✓ Generates video from dental photo
- ✓ Teeth remain visible throughout
- ✓ Takes less than 60 seconds
- ✓ System remains stable

## Next Steps
1. Install environment on dk-dtc-eatest
2. Test LTX-Video Q8 with dental images
3. Create minimal API server
4. Validate with single TTS instance