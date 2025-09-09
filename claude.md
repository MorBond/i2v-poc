# Claude Context for I2V-POC

## How to Use This File
When starting a new Claude Code session, reference this file to maintain context:
```
Please read the context from C:\git\i2v-poc\claude.md and C:\git\i2v-poc\project_context.md
```

## Current Working Directory
```
C:\git\i2v-poc
```

## Active Tasks
- [ ] Set up Python environment with CUDA support
- [ ] Install LTX-Video Q8 and dependencies
- [ ] Download required models from HuggingFace
- [ ] Create minimal PoC server
- [ ] Test with dental images

## Key Decisions Made
1. Using LTX-Video Q8 (quantized) for better performance
2. Python/FastAPI for future cloud compatibility
3. Starting with minimal PoC before full implementation
4. Static token auth for prototype phase

## Important Paths
- Project Root: `C:\git\i2v-poc`
- Models: `C:\git\i2v-poc\models`
- Virtual Environment: `C:\git\i2v-poc\venv`
- LTX-Video: `C:\git\i2v-poc\LTX-Video`

## API Endpoints (PoC)
```
POST /generate-video
{
    "image": "base64_png_string",
    "token": "DEMO_TOKEN"
}
```

## Current Implementation Status
- Environment Setup: Not started
- LTX-Video Integration: Not started
- API Server: Not started
- Testing: Not started

## Notes for Claude Code Session
1. Always activate venv before running Python commands
2. Use `--low_vram` flag with LTX-Video
3. Default video config: 5s, 720p, 30fps, 151 frames
4. Monitor GPU usage during video generation
5. Expected generation time: 20-35 seconds