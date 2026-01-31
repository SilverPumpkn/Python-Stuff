from PIL import Image
import os
import glob

def extract_sprites(filename, output_dir="TWICE_sprites"):
    """Extract individual frames from a sprite sheet"""
    
    # Open the sprite sheet
    sprite_sheet = Image.open(filename)
    sheet_width, sheet_height = sprite_sheet.size
    
    # Create output directory
    base_name = os.path.splitext(os.path.basename(filename))[0]
    output_path = os.path.join(output_dir, base_name)
    os.makedirs(output_path, exist_ok=True)
    
    # Auto-detect number of frames (assuming square-ish frames)
    # You might need to adjust this logic
    estimated_frame_size = sheet_height  # Assume frames are roughly square
    num_frames = sheet_width // estimated_frame_size
    
    # If that doesn't work, try common sprite sheet sizes
    if num_frames < 2:
        for test_frames in [50, 36, 32, 24, 20, 16, 12, 10, 8, 6, 4]:
            if sheet_width % test_frames == 0:
                num_frames = test_frames
                break
    
    frame_width = sheet_width // num_frames
    frame_height = sheet_height
    
    print(f"\nProcessing {filename}")
    print(f"Detected {num_frames} frames of size {frame_width}x{frame_height}")
    
    # Extract each frame
    for i in range(num_frames):
        left = i * frame_width
        frame = sprite_sheet.crop((left, 0, left + frame_width, frame_height))
        frame.save(os.path.join(output_path, f"frame_{i:02d}.png"))
    
    return num_frames

# Process all sprite sheets
for sprite_file in glob.glob("TWICE_Anniversary/*.png"):
    if "overlay" not in sprite_file:  # Skip overlay versions if needed
        extract_sprites(sprite_file)

print("\nAll sprites extracted!")