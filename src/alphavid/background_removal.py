import cv2
from rembg import remove
import os

def process_video_frames(video_path, output_dir):
    """
    Processes a video, removes the background from each frame, and saves them
    as transparent PNG files.

    Args:
        video_path (str): The path to the input video file.
        output_dir (str): The directory to save the output PNG files.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Error: Could not open video file {video_path}")
        return

    frame_count = 0
    print(f"Processing video: {video_path}...")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        print(f"  - Processing frame {frame_count}...")
        
        # Use rembg to remove the background. It returns a transparent image.
        transparent_frame = remove(frame)

        # Create the output filename
        output_path = os.path.join(output_dir, f"frame_{frame_count:05d}.png")
        
        # Save the frame as a PNG file with a transparent background
        cv2.imwrite(output_path, transparent_frame)
        
        frame_count += 1

    cap.release()
    print("Video processing complete. All frames saved.")
