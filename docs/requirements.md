# I2V-POC Requirements Document

## Business Requirements
- **Client**: 3Shape
- **Product**: TTS (Teeth Tracking Software)
- **Need**: Generate videos from dental photos showing natural head movement while maintaining teeth visibility

## Functional Requirements

### Input Requirements
- **Source**: Profile photo from TTS software
- **Format**: PNG (preferred)
- **Encoding**: Base64
- **Content**: Clear visible smiling human face with teeth

### Output Requirements
- **Duration**: 5 seconds (configurable)
- **Resolution**: 720p (1280x720) default
- **Frame Rate**: 30fps
- **Format**: MP4 (H.264 codec)
- **Frames**: 151 (5s × 30fps + 1 for LTX divisibility)

### Video Content Requirements
- Eyes and mouth must remain visible throughout
- Natural subtle head movements
- Clear teeth visibility especially during smiles
- Movement pattern as specified in prompt

## Technical Requirements

### Hardware
- **PC Name**: dk-dtc-eatest
- **OS**: Windows 11
- **CPU**: Intel i7 10th Gen
- **RAM**: 64GB
- **GPU**: NVIDIA RTX 5060 Ti 16GB
- **Network**: 3Shape domain intranet

### Software
- **Python**: 3.10.12
- **CUDA**: 12.6
- **PyTorch**: >= 2.5.1
- **AI Model**: LTX-Video Q8 (quantized version)

## API Requirements

### Endpoints
```
POST /generate-video
Request:
{
    "image": "base64_encoded_png",
    "token": "auth_token",
    "video_config": {
        "duration": 5,
        "resolution": "720p",
        "fps": 30,
        "format": "mp4"
    },
    "prompt": "[optional custom prompt]"
}

Response:
{
    "job_id": "uuid",
    "status": "completed",
    "video_path": "path_or_base64"
}
```

### Authentication
- Static token for PoC phase: "DEMO_TOKEN"
- Future: Integration with 3Shape licensing system

### Network Access
- Must be accessible from any PC on 3Shape intranet
- Future: Support for external customer PCs behind NAT/firewall

## Performance Requirements
- Video generation: < 60 seconds
- API response: Immediate acknowledgment
- Concurrent requests: 1 (for PoC)

## Default Prompt
"Keeping eye contact, slight smile then big happy smile then almost closed mouth while turning head a bit to the left, then smile again, subtle laugh while looking briefly to the right then back at camera while turning head slightly to the right then tilting slightly upwards, big smile facing front and looking straight ahead slight smile."

## Compliance
- HIPAA/GDPR compliance handled by consuming TTS application
- No patient data stored by the API

## Future Considerations
- Cloud deployment capability
- Horizontal scaling with job queues
- WebSocket support for real-time progress
- Batch processing
- Multiple concurrent requests