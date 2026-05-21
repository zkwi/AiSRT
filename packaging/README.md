# Packaging Notes

The default GitHub Release ZIP is a lightweight source package built by `scripts/build_portable.ps1`.
It intentionally does not bundle Python, PyTorch/CUDA runtime libraries, model weights, FFmpeg, caches, media, generated subtitles, screenshots or logs.

The ZIP includes `AISRT.bat` for the lowest-friction path. Users can extract the archive and double-click it; on first launch it installs Python dependencies into the local `.venv` through `install_runtime.bat`, then opens the GUI. This keeps the downloadable package small while avoiding a multi-step setup for most users.

`aisrt_portable.spec` is kept only as an optional maintainer experiment for full-runtime PyInstaller builds. It is not used for the default Release asset.
