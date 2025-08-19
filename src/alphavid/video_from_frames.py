import cv2
import os

def create_video_from_frames(input_dir, output_video_path, fps=30):
    """
    Combines a sequence of transparent PNG frames into a single video file.

    Args:
        input_dir (str): Directory containing the input PNG frames.
        output_video_path (str): The path to the output video file.
        fps (int): The frames per second for the output video.
    """
    # Get a list of all image files in the input directory, sorted by name
    frame_files = [os.path.join(input_dir, f) for f in sorted(os.listdir(input_dir)) if f.endswith('.png')]

    if not frame_files:
        print(f"Error: No PNG files found in the directory: {input_dir}")
        return

    # Read the first frame to get dimensions
    first_frame = cv2.imread(frame_files[0], cv2.IMREAD_UNCHANGED)
    if first_frame is None:
        print(f"Error: Could not read the first frame at {frame_files[0]}")
        return

    height, width, _ = first_frame.shape
    
    # Define the codec and create a VideoWriter object
    # The 'mp4v' codec works well for MP4 files.
    fourcc = cv2.VideoWriter_fourcc(*'mp4v') 
    video_writer = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

    if not video_writer.isOpened():
        print("Error: Could not create the video writer object.")
        return

    print(f"Starting video creation from frames in: {input_dir}")

    # Loop through the frames and write them to the video
    for i, frame_file in enumerate(frame_files):
        # Read the frame with its alpha (transparency) channel
        frame = cv2.imread(frame_file, cv2.IMREAD_UNCHANGED)
        
        # If the frame has an alpha channel, convert it to a 3-channel BGR image
        # for VideoWriter, which doesn't handle the alpha channel directly.
        if frame.shape[2] == 4:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
        
        video_writer.write(frame)
        
        # Print progress every 10 frames
        if (i + 1) % 10 == 0:
            print(f"  - Added {i + 1} frames to the video...")

    # Release the video writer
    video_writer.release()
    print(f"Video creation complete. Saved to: {output_video_path}")
