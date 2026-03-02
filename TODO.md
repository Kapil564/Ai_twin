# Project TODO

This file outlines the steps and requirements necessary to get the **AI Twin** project up and running, as well as future tasks for development.

## Prerequisites

- Python 3.8 or newer
- Git
- Virtual environment support (venv)
- Access to Hugging Face for downloading pretrained weights

## Setup Steps

1. **Clone repository** (already done).
2. **Create and activate virtual environment**:
   ```bash
   python -m venv twin-env
   .\twin-env\Scripts\activate      # Windows
   source twin-env/bin/activate       # macOS/Linux
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Download pretrained weights**:
   ```bash
   python -c "from huggingface_hub import snapshot_download; snapshot_download('KwaiVGI/LivePortrait', local_dir='./pretrained_weights')"
   ```
5. **Create `.env` file** and add any necessary environment variables (e.g., API keys, configuration overrides).

6. **Run the application**:
   ```bash
   python main.py
   ```

## Development Tasks

- [ ] Add unit tests and a `tests/` folder
- [ ] Document configuration options in `src/config` and `config.py`
- [ ] Implement CI workflow (GitHub Actions) for linting and testing
- [ ] Improve README with usage examples and screenshots
- [ ] Refactor modules for clearer separation and dependency injection

## Optional Enhancements

- [ ] Support packaging into a wheel or executable
- [ ] Add Docker support
- [ ] Implement a web UI with Gradio enhancements

---

Keep this file updated as the project evolves and new requirements are identified.