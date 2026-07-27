# ============================================================
#  KAPIL AI TWIN — FULL SETUP & RUN GUIDE
# ============================================================

# ────────────────────────────────────────────────────────────
# STEP 1 — PREREQUISITES
# ────────────────────────────────────────────────────────────

# 1a. Python 3.10+ — python.org
# 1b. Git — git-scm.com
# 1c. FFmpeg (Windows quick install via WinGet):
winget install Gyan.FFmpeg

#     Alternatively, download from ffmpeg.org and add the bin directory to system PATH.
#     Verify installation:
ffmpeg -version

# 1d. Ollama — ollama.ai → download & install
#     Make sure the Ollama background service is active, then pull your model:
ollama pull llama3.1

# ────────────────────────────────────────────────────────────
# STEP 2 — PROJECT SETUP & VIRTUAL ENVIRONMENT
# ────────────────────────────────────────────────────────────

# Navigate to project folder
cd C:\Users\kapil\Desktop\projects\Ai twin\Ai twin

# Create virtual environment if not already created
python -m venv twin-env

# Activate virtual environment
twin-env\Scripts\activate        # Windows PowerShell / CMD
# source twin-env/bin/activate   # Mac/Linux

# ────────────────────────────────────────────────────────────
# STEP 3 — INSTALL PYTORCH (CUDA for Nvidia GPU)
# ────────────────────────────────────────────────────────────

pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify GPU availability:
python -c "import torch; print('CUDA:', torch.cuda.is_available())"
# Should print: CUDA: True

# ────────────────────────────────────────────────────────────
# STEP 4 — INSTALL DEPENDENCIES
# ────────────────────────────────────────────────────────────

pip install -r requirements.txt

# ────────────────────────────────────────────────────────────
# STEP 5 — CLONE & PREPARE LIVEPORTRAIT
# ────────────────────────────────────────────────────────────

# Clone upstream LivePortrait if not present:
git clone https://github.com/KwaiVGI/LivePortrait liveportrait

# Install LivePortrait requirements
cd liveportrait
pip install -r requirements.txt
cd ..

# ────────────────────────────────────────────────────────────
# STEP 6 — DOWNLOAD PRETRAINED WEIGHTS (~2GB)
# ────────────────────────────────────────────────────────────

cd liveportrait
python -c "from huggingface_hub import snapshot_download; snapshot_download('KwaiVGI/LivePortrait', local_dir='./pretrained_weights')"
cd ..

# ────────────────────────────────────────────────────────────
# STEP 7 — SET UP ASSETS & OUTPUT FOLDERS
# ────────────────────────────────────────────────────────────

# Ensure required directories exist
mkdir assets
mkdir outputs

# Place your custom media files in assets/:
#   assets/my_portrait.jpg    ← your front-facing photo
#   assets/driver_video.mp4   ← your facial movement driver video

# ────────────────────────────────────────────────────────────
# STEP 8 — SET UP .env FILE
# ────────────────────────────────────────────────────────────

# Create/verify .env in the project root directory with key=value pairs:

OLLAMA_MODEL=llama3.1
PORTRAIT_PATH=assets/my_portrait.jpg
DRIVER_VIDEO=assets/driver_video.mp4

# Optional: Fish Audio / OpenAI API credentials (if upgrading voice/brain)
# FISH_API_KEY=your_fish_api_key
# FISH_MODEL_ID=your_fish_model_id
# OPENAI_API_KEY=your_openai_api_key

# ────────────────────────────────────────────────────────────
# STEP 9 — TEST INDIVIDUAL MODULES
# ────────────────────────────────────────────────────────────

# Test 1: Brain (Ollama service must be running: `ollama serve`)
python modules/brain.py

# Test 2: Voice (Edge TTS — free, no API key required)
python modules/voice.py
# Check output at outputs/test_voice.mp3

# Test 3: Face animation
python modules/face.py
# Or run LivePortrait inference directly:
python liveportrait/inference.py --source assets/my_portrait.jpg --driving assets/driver_video.mp4 --output-dir outputs/

# ────────────────────────────────────────────────────────────
# STEP 10 — RUN THE FULL AI TWIN
# ────────────────────────────────────────────────────────────

# Terminal 1 — Start Ollama server
ollama serve

# Terminal 2 — Run CLI mode
python main.py

# Terminal 2 — Or run Web UI mode (Gradio)
python ui.py
# Access dashboard at http://localhost:7860

# ────────────────────────────────────────────────────────────
# FOLDER STRUCTURE
# ────────────────────────────────────────────────────────────

# Ai twin/
# ├── .env                  ← Environment variables
# ├── config.py             ← Config loader (reads .env)
# ├── main.py               ← CLI runner / pipeline controller
# ├── ui.py                 ← Gradio Web UI launcher
# ├── requirements.txt      ← Core Python dependencies
# ├── modules/
# │   ├── brain.py          ← Ollama Llama 3.1 LLM integration
# │   ├── voice.py          ← Edge TTS (en-IN-PrabhatNeural)
# │   └── face.py           ← LivePortrait animation & audio stitching
# ├── liveportrait/         ← LivePortrait model & inference scripts
# ├── assets/
# │   ├── my_portrait.jpg   ← Target photo
# │   └── driver_video.mp4  ← Driving video
# └── outputs/              ← Generated audio & video files

# ────────────────────────────────────────────────────────────
# COMMON TROUBLESHOOTING & FIXES
# ────────────────────────────────────────────────────────────

# 1. ModuleNotFoundError: config
#    → Always run python commands from the project root directory.

# 2. SyntaxError in config.py / NameError: name 'llama3' is not defined
#    → Ensure OLLAMA_MODEL default in config.py is a quoted string:
#      OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")

# 3. UnicodeEncodeError ('charmap' codec can't encode character)
#    → Fixed in modules/voice.py and modules/face.py by replacing non-ASCII symbols.

# 4. ffmpeg not found / FileNotFoundError
#    → Install FFmpeg via WinGet: `winget install Gyan.FFmpeg`
#      modules/face.py automatically searches WinGet installation paths.

# 5. Ollama connection refused
#    → Ensure `ollama serve` is running in a separate terminal.

# ────────────────────────────────────────────────────────────
# UPGRADE OPTIONS
# ────────────────────────────────────────────────────────────
# Option A: Fish Audio — Add FISH_API_KEY & FISH_MODEL_ID in .env
# Option B: ElevenLabs — Use ElevenLabs API for custom voice clone
# Option C: Local Coqui TTS — `pip install TTS`
