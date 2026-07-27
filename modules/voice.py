import asyncio
import os
import edge_tts

# No API key needed — completely free
VOICE = "en-IN-PrabhatNeural"  # Indian male voice — closest to you
# Other good options:
# "en-US-GuyNeural"       — American male
# "en-GB-RyanNeural"      — British male
# "en-IN-NeerjaNeural"    — Indian female

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

async def _generate(text: str, output_path: str):
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(output_path)

def text_to_speech(text: str, filename: str = "response.mp3") -> str:
    output_path = os.path.join(OUTPUT_DIR, filename)
    asyncio.run(_generate(text, output_path))
    print(f"[Voice] Audio saved -> {output_path}")
    return output_path

if __name__ == "__main__":
    test_text = "yo what's up, it's Kapil. this is my AI twin talking."
    path = text_to_speech(test_text, "test_voice.mp3")
    print("Open outputs/test_voice.mp3 to hear it")