from modules.brain import get_response
from modules.voice import text_to_speech
from modules.face import animate_face
import os, time

os.makedirs("outputs", exist_ok=True)

def run_twin(user_input: str) -> dict:
    timestamp = str(int(time.time()))
    
    print(f"\n[Input] {user_input}")
    
    # 1. Generate text response
    print("[Brain] Thinking...")
    text = get_response(user_input)
    print(f"[Brain] {text}")
    
    # 2. Convert text to your cloned voice
    print("[Voice] Generating audio...")
    audio_path = text_to_speech(text, f"audio_{timestamp}.wav")
    
    # 3. Animate your face with the audio
    print("[Face] Animating...")
    video_path = animate_face(audio_path, f"video_{timestamp}.mp4")
    
    return {
        "text": text,
        "audio": audio_path,
        "video": video_path
    }

# Terminal mode
if __name__ == "__main__":
    print("🤖 AI Twin Ready. Type to talk.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["quit", "exit"]:
            break
        result = run_twin(user_input)
        print(f"\nTwin: {result['text']}")
        print(f"Video: {result['video']}\n")