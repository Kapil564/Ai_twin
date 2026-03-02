# AI Twin

`AI Twin` is an application focused on live portrait animation and retargeting, with support for both human and animal subjects. The project integrates Gradio-based user interfaces, model inference pipelines, and utilities for handling landmarks, motion extraction, and appearance features.

## Key Features

- Real-time portrait animation using pretrained models from the LivePortrait repository
- Support for animal and human landmarks, with specialized pipelines (`live_portrait_pipeline_animal`, `live_portrait_pipeline`)
- Modular architecture separating configuration, inference logic, and UI components
- Utilities for cropping, camera handling, and retargeting
- Built-in support for working with pretrained weights and model downloads

## Repository Structure

To help contributors quickly orient themselves, here's an example tree of the top‑level folders and some of the most important files:

```
AI Twin/
├── config.py                   # top-level configuration helper
├── main.py                     # application entry point
├── ui.py                       # user interface launcher (Gradio)
├── assets/                     # static assets and documentation
│   └── ...
├── liveportrait/               # bundled LivePortrait project code
│   ├── app.py
│   ├── inference.py
│   ├── modules/                # core networks and utilities (see original repo)
│   └── ...
├── src/                        # application source code & pipeline logic
│   ├── gradio_pipeline.py
│   ├── live_portrait_pipeline.py
│   ├── config/                 # config definitions in Python and YAML
│   └── utils/                  # miscellaneous helpers and runners
├── modules/                    # app‑specific modules (face, voice, brain, etc.)
│   ├── face.py
│   ├── voice.py
│   └── brain.py
├── outputs/                    # generated outputs (videos, images)
├── pretrained_weights/         # downloaded or cached model weights
└── twin-env/                   # Python virtual environment (ignored by git)
```

Above structure is meant for quick reference; individual subdirectories contain additional nested files. See `assets/docs/directory-structure.md` for a detailed view of the `pretrained_weights` layout.


## Module Overview

The project uses a combination of **common modules** sourced from the LivePortrait codebase and **unique, application‑specific modules**.

### Common (imported) modules
These are found inside `liveportrait/src/modules` and provide the core neural networks and utilities for animation:

- `appearance_feature_extractor.py`
- `convnextv2.py`
- `dense_motion.py`
- `motion_extractor.py`
- `spade_generator.py`
- `stitching_retargeting_network.py`
- `util.py`
- `warping_network.py`

They are part of the upstream LivePortrait project and should not be edited directly unless syncing changes with the original repository.

### Project‑specific modules
Located at the top level `modules/` directory, these are tailored to this AI Twin application:

- `face.py` – face processing and helper logic
- `voice.py` – voice synthesis or audio handling
- `brain.py` – decision‑making, orchestration, or AI logic

Additional custom code resides under `src/` (e.g. `gradio_pipeline.py`, `live_portrait_pipeline.py`) which glues together configuration, inference, and UI.

Feel free to extend or refactor these modules to add new features or personalise behaviour.

## Getting Started

1. **Set up virtual environment**
   ```bash
   python -m venv twin-env
   .\twin-env\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Obtain pretrained weights**
   ```bash
   python -c "from huggingface_hub import snapshot_download; snapshot_download('KwaiVGI/LivePortrait', local_dir='./pretrained_weights')"
   ```

3. **Configure environment variables**
   Create a `.env` file in the project root and specify any required configuration keys.

4. **Run the application**
   ```bash
   python main.py
   ```

## Development Notes

- Modify configuration in `src/config` or `config.py` as necessary.
- Tests and additional utilities can be added under `src/utils` or `tests` (not present yet).

## License

This project includes components from the LivePortrait repository (see `liveportrait/LICENSE`) and is intended for research and development purposes.

## Acknowledgments

- The original LivePortrait project and pretrained models
- Hugging Face for model distribution
