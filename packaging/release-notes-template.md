# AISRT v$Version

## 简体中文

本次发布重点降低普通用户的首次使用门槛，同时保持 Release 包足够轻量。Windows portable ZIP 现在提供 `AISRT.bat` 一键启动入口，首次启动会自动安装 Python 依赖到本地 `.venv`，后续直接打开 GUI；模型权重、PyTorch/CUDA、FFmpeg 和运行缓存仍不随包分发，避免下载体积失控。

### 主要变化

- 新增识别过程中的 `movie.preview.srt` 预览字幕，长视频处理时可以先查看已完成片段；完整处理成功后会删除预览并重写最终 `movie.srt`。
- Windows portable ZIP 新增 `AISRT.bat`，普通用户解压后优先双击它；`start_gui.bat` 和 `open_shell.bat` 保留给手动启动和排查。
- `install_runtime.bat` 会清晰报告依赖安装失败；环境检查发现 FFmpeg 等问题时给出警告，但不阻止 GUI 打开。
- README 和英文 README 重新整理首屏介绍、快速入口、SEO 关键词、预览字幕说明和发布包说明。
- 刷新中英文 GUI 截图，移除旧截图里的本机路径。
- 打包规则新增一键启动器、英文 README 和 forbidden payload 检查，继续排除模型、运行时、缓存、媒体、字幕和日志。
- GUI 图标资源改为集中打包到 `aisrt/assets/icons/`，并补充对应测试。

### 发布资产

- `AiSRT-v$Version-windows-portable.zip`：轻量 Windows 包，包含源码、`AISRT.bat` 一键启动脚本和依赖文件。
- `aisrt-$Version-py3-none-any.whl`：Python wheel，适合手动安装的用户。
- `SHA256SUMS.txt`：发布资产 SHA256 校验值。

### 注意事项

- 为控制安装包大小，Python、PyTorch/CUDA、模型权重和 FFmpeg 不随 ZIP 分发。
- 解压 ZIP 后优先双击 `AISRT.bat`。首次启动会自动调用 `install_runtime.bat` 创建 `.venv` 并安装 Python 依赖，后续会直接打开 GUI。
- 使用远程模型 ID 时，AISRT 会在首次运行时下载模型权重到配置的 Hugging Face 缓存目录。
- FFmpeg 和 ffprobe 需要单独安装，并确保可在 `PATH` 中直接运行。

## English

This release focuses on lowering the first-run barrier for regular users while keeping the release package small. The Windows portable ZIP now includes a one-click `AISRT.bat` launcher. On first launch it installs Python dependencies into the local `.venv`; later launches open the GUI directly. Model weights, PyTorch/CUDA, FFmpeg and runtime caches are still not bundled, so the download stays lightweight.

### Highlights

- Added `movie.preview.srt` during ASR recognition so long jobs can be inspected before final post-processing rewrites `movie.srt`.
- Added `AISRT.bat` to the Windows portable ZIP for the primary user path; `start_gui.bat` and `open_shell.bat` remain for manual startup and troubleshooting.
- Improved `install_runtime.bat` failure handling for dependency installation; environment issues such as missing FFmpeg are shown as warnings without blocking the GUI.
- Reworked the Chinese and English README files for first-time users, search discoverability, preview subtitles and release-package expectations.
- Refreshed Chinese and English GUI screenshots without local private paths.
- Hardened portable packaging checks for the launcher, bilingual README files and forbidden payloads while continuing to exclude models, runtimes, caches, media, subtitles and logs.
- Packaged the refreshed GUI SVG icon set under `aisrt/assets/icons/` and added matching tests.

### Assets

- `AiSRT-v$Version-windows-portable.zip`: lightweight Windows package with source code, the one-click `AISRT.bat` launcher and dependency files.
- `aisrt-$Version-py3-none-any.whl`: Python wheel for users who prefer manual Python installation.
- `SHA256SUMS.txt`: SHA256 checksums for release assets.

### Notes

- To keep the download small, Python, PyTorch/CUDA, model weights and FFmpeg are not bundled in the ZIP.
- After extracting the ZIP, double-click `AISRT.bat` first. The first launch calls `install_runtime.bat` automatically to create `.venv` and install Python dependencies; later launches open the GUI directly.
- When remote model IDs are used, AISRT downloads model weights to the configured Hugging Face cache on first use.
- FFmpeg and ffprobe must be installed separately and available in `PATH`.
