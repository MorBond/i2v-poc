#!/usr/bin/env python3
"""
Create a test image for I2V-POC testing
Creates a simple face-like image with visible "teeth"
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_test_dental_image(filename="test_dental.png"):
    """Create a simple test image with a face and visible teeth"""
    
    # Create a new image with white background
    width, height = 512, 512
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    
    # Draw a simple face
    # Face circle
    face_center = (width//2, height//2)
    face_radius = 150
    draw.ellipse(
        [face_center[0]-face_radius, face_center[1]-face_radius,
         face_center[0]+face_radius, face_center[1]+face_radius],
        fill='#FDBCB4', outline='#8B4513', width=3
    )
    
    # Eyes
    eye_y = face_center[1] - 50
    eye_spacing = 60
    eye_radius = 20
    # Left eye
    draw.ellipse(
        [face_center[0]-eye_spacing-eye_radius, eye_y-eye_radius,
         face_center[0]-eye_spacing+eye_radius, eye_y+eye_radius],
        fill='white', outline='black', width=2
    )
    draw.ellipse(
        [face_center[0]-eye_spacing-10, eye_y-10,
         face_center[0]-eye_spacing+10, eye_y+10],
        fill='#4169E1'
    )
    # Right eye
    draw.ellipse(
        [face_center[0]+eye_spacing-eye_radius, eye_y-eye_radius,
         face_center[0]+eye_spacing+eye_radius, eye_y+eye_radius],
        fill='white', outline='black', width=2
    )
    draw.ellipse(
        [face_center[0]+eye_spacing-10, eye_y-10,
         face_center[0]+eye_spacing+10, eye_y+10],
        fill='#4169E1'
    )
    
    # Nose
    nose_top = (face_center[0], face_center[1] - 20)
    nose_bottom = (face_center[0], face_center[1] + 20)
    draw.line([nose_top, nose_bottom], fill='#8B4513', width=2)
    
    # Mouth with visible teeth
    mouth_y = face_center[1] + 60
    mouth_width = 80
    mouth_height = 30
    
    # Draw mouth opening
    draw.arc(
        [face_center[0]-mouth_width, mouth_y-mouth_height,
         face_center[0]+mouth_width, mouth_y+mouth_height],
        start=0, end=180, fill='#8B0000', width=3
    )
    
    # Draw teeth (simple rectangles)
    tooth_width = 12
    tooth_height = 15
    num_teeth = 6
    teeth_start_x = face_center[0] - (num_teeth * tooth_width) // 2
    
    for i in range(num_teeth):
        x = teeth_start_x + i * tooth_width
        draw.rectangle(
            [x, mouth_y-5, x+tooth_width-2, mouth_y-5+tooth_height],
            fill='white', outline='gray'
        )
    
    # Add some hair
    draw.arc(
        [face_center[0]-face_radius-20, face_center[1]-face_radius-40,
         face_center[0]+face_radius+20, face_center[1]],
        start=180, end=0, fill='#654321', width=20
    )
    
    # Add text
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    draw.text((width//2, height-30), "Test Dental Image", 
              fill='black', anchor='mm', font=font)
    
    # Save the image
    image.save(filename)
    print(f"✅ Created test image: {filename}")
    print(f"   Size: {width}x{height}")
    print(f"   Format: PNG")
    
    return filename

if __name__ == "__main__":
    create_test_dental_image()
    print("\nYou can now use this image to test the API:")
    print("  python tests/test_client.py test_dental.png")