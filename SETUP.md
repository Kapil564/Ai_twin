# ============================================================
#  KAPIL AI TWIN — FULL SETUP & RUN GUIDE
# ============================================================

# ────────────────────────────────────────────────────────────
# STEP 1 — PREREQUISITES (install these manually)
# ────────────────────────────────────────────────────────────

# 1a. Python 3.10+ — python.org
# 1b. Git — git-scm.com
# 1c. FFmpeg — ffmpeg.org → add to PATH
#     Windows: download → extract → add bin folder to system PATH
#     Test: ffmpeg -version
# 1d. Ollama — ollama.ai → download & install
#     Then pull your model:
ollama pull llama3.1

# ────────────────────────────────────────────────────────────
# STEP 2 — PROJECT SETUP
# ────────────────────────────────────────────────────────────

# Create project folder & virtual environment
cd C:\Users\kapil\Desktop\projects\Ai twin

python -m venv twin-env
twin-env\Scripts\activate        # Windows
# source twin-env/bin/activate   # Mac/Linux

# ────────────────────────────────────────────────────────────
# STEP 3 — INSTALL PYTORCH (CUDA for Nvidia GPU)
# ────────────────────────────────────────────────────────────

pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify GPU works:
python -c "import torch; print('CUDA:', torch.cuda.is_available())"
# Should print: CUDA: True

# ────────────────────────────────────────────────────────────
# STEP 4 — INSTALL ALL PACKAGES
# ────────────────────────────────────────────────────────────

pip install -r requirements.txt

# ────────────────────────────────────────────────────────────
# STEP 5 — CLONE LIVEPORTRAIT
# ────────────────────────────────────────────────────────────

git clone https://github.com/KwaiVGI/LivePortrait liveportrait
cd liveportrait
pip install -r requirements.txt
cd ..

# ────────────────────────────────────────────────────────────
# STEP 6 — DOWNLOAD LIVEPORTRAIT MODELS (~2GB)
# ────────────────────────────────────────────────────────────

cd liveportrait
python -c "from huggingface_hub import snapshot_download; snapshot_download('KwaiVGI/LivePortrait', local_dir='./pretrained_weights')"
cd ..

# ────────────────────────────────────────────────────────────
# STEP 7 — SET UP ASSETS FOLDER
# ────────────────────────────────────────────────────────────

# Create folders
mkdir assets
mkdir outputs

# Add these files manually to assets/:
#   assets/my_portrait.jpg    ← your front facing photo
#   assets/driver_video.mp4   ← your webcam talking video

# ────────────────────────────────────────────────────────────
# STEP 8 — SET UP .env FILE
# ────────────────────────────────────────────────────────────

# Create a .env file in the root folder with this content:
# (no quotes needed around values)

FISH_API_KEY=your-fish-api-key
FISH_MODEL_ID=your-fish-model-id
OLLAMA_MODEL=llama3.1
PORTRAIT_PATH=assets/my_portrait.jpg
DRIVER_VIDEO=assets/driver_video.mp4

# ────────────────────────────────────────────────────────────
# STEP 9 — TEST EACH MODULE INDIVIDUALLY
# ────────────────────────────────────────────────────────────

# Test 1: Brain (Ollama must be running in background)
python modules/brain.py

# Test 2: Voice
python modules/voice.py
# Check outputs/test_voice.mp3

# Test 3: Face animation
cd liveportrait
python inference.py --source ../assets/my_portrait.jpg --driving ../assets/driver_video.mp4 --output-dir ../outputs/
cd ..
# Check outputs/ for generated video

# ────────────────────────────────────────────────────────────
# STEP 10 — RUN THE FULL AI TWIN
# ────────────────────────────────────────────────────────────

# Terminal 1 — make sure Ollama is running
ollama serve

# Terminal 2 — run the twin (text mode)
python main.py

# Terminal 2 — OR run with Gradio UI
python ui.py
# Opens browser at http://localhost:7860

# ────────────────────────────────────────────────────────────
# FOLDER STRUCTURE (final)
# ────────────────────────────────────────────────────────────

# ai-twin/
# ├── .env
# ├── config.py
# ├── main.py
# ├── ui.py
# ├── requirements.txt
# ├── modules/
# │   ├── brain.py          ← Ollama (llama3.1)
# │   ├── voice.py          ← Edge TTS
# │   └── face.py           ← LivePortrait
# ├── liveportrait/         ← cloned repo
# ├── assets/
# │   ├── my_portrait.jpg
# │   └── driver_video.mp4
# └── outputs/              ← all generated files saved here

# ────────────────────────────────────────────────────────────
# COMMON ERRORS & FIXES
# ────────────────────────────────────────────────────────────

# ModuleNotFoundError: config
#   → Run from project root, not from inside modules/

# CUDA not available
#   → Reinstall torch with correct CUDA version above

# ffmpeg not found
#   → Add ffmpeg to system PATH and restart terminal

# Ollama connection refused
#   → Run: ollama serve (in a separate terminal)

# LivePortrait frozen video
#   → Convert driver video: ffmpeg -i driver_video.mp4 -c:v libx264 driver_fixed.mp4

# ────────────────────────────────────────────────────────────
# UPGRADE VOICE TO YOUR ACTUAL VOICE (later)
# ────────────────────────────────────────────────────────────

# Option A: Fish Audio — add credits at fish.audio → billing
# Option B: ElevenLabs — upgrade to starter plan for voice cloning
# Option C: Coqui TTS — fully local, free, train on your voice
#   pip install TTS
#   tts --model_name tts_models/en/ljspeech/tacotron2-DDC --text "hello"
