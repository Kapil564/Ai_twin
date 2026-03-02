import subprocess
import os
from config import PORTRAIT_PATH, DRIVER_VIDEO, OUTPUT_DIR

def animate_face(audio_path: str, output_filename: str = "twin_response.mp4") -> str:
    output_path = os.path.join(OUTPUT_DIR, output_filename)
    
    # LivePortrait generates a video driven by your driver video
    # then we replace its audio with Fish Audio output
    temp_video = os.path.join(OUTPUT_DIR, "temp_animated.mp4")
    
    # Step 1: Run LivePortrait to animate your face
    subprocess.run([
        "python", "liveportrait/inference.py",
        "--source", PORTRAIT_PATH,
        "--driving", DRIVER_VIDEO,
        "--output", temp_video
    ], check=True)
    
    # Step 2: Replace video audio with your cloned voice
    subprocess.run([
        "ffmpeg", "-y",
        "-i", temp_video,
        "-i", audio_path,
        "-map", "0:v",
        "-map", "1:a",
        "-c:v", "copy",
        "-shortest",
        output_path
    ], check=True)
    
    print(f"[Face] Video saved → {output_path}")
    return output_path