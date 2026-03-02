# Virtual environment
venv/
ENV/
twin-env/

…

# LivePortrait vendor code (keep out of Git)
liveportrait/

# Assets (personal media that should not be committed)
assets/
liveportrait# Virtual environment
venv/
ENV/
twin-env/

…

# LivePortrait vendor code (keep out of Git)
liveportrait/

# Assets (personal media that should not be committed)
assets/
liveportrait
# Assets Directory

This folder is intended to hold personal media used by the project. For privacy and size reasons, the contents are **not tracked by Git**.

Typical files you might place here:

- `my_portrait.jpg` 
or `my_face.png` — still images for source animation.
- `driver_video.mp4` — a video used to drive the live portrait model.
- `driver_fixed.mp4` — preprocessed/trimmed version of the driver video.
- `voice/` — directory containing any audio samples, recordings, or synthesized speech used by the `voice.py` module.

> **Note:** add your own files with differing names as needed; just avoid committing any real personal media to the repository.

If you want to share sample media, consider creating a separate `assets/examples` folder (which can be committed) or provide download links in the README.