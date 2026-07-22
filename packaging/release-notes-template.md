# AISRT v$Version

## 简体中文

本次 Safety Hotfix 重点保护批量字幕输出和已有用户文件。AISRT 现在会在加载模型前检查批内输出冲突，严格拒绝无效 SRT，并通过原子替换写入字幕；模型权重、PyTorch/CUDA、FFmpeg 和运行缓存仍不随包分发。

### 主要变化

- 批量任务在模型加载前统一规划最终字幕、翻译字幕和预览字幕；同名目标会直接阻止开始，不再静默覆盖。
- 不再按媒体文件名删除同名 `.txt` 或 `.raw.srt`，用户笔记和其他工具生成的文件保持不变。
- 最终字幕、翻译字幕和预览字幕改为原子替换写入；替换失败时保留已有文件。
- 无效、部分损坏或空 SRT 会明确失败且不写输出；翻译输入与输出路径相同时也会拒绝执行。
- 新增覆盖上述数据安全边界的回归测试，并同步更新中英文说明。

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

This Safety Hotfix protects batch subtitle output and existing user files. AISRT now checks batch-internal output collisions before loading models, strictly rejects invalid SRT input, and writes subtitles through atomic replacement. Model weights, PyTorch/CUDA, FFmpeg, and runtime caches remain unbundled.

### Highlights

- Plans final, translated, and preview subtitle targets before model loading; duplicate targets stop the batch instead of being silently overwritten.
- No longer deletes same-stem `.txt` or `.raw.srt` files that may belong to users or other tools.
- Writes final, translated, and preview subtitles through atomic replacement so failed writes preserve existing files.
- Rejects invalid, partially malformed, or empty SRT input without writing output, and refuses translation when input and output paths are the same.
- Adds regression coverage for these data-safety boundaries and updates the bilingual documentation.

### Assets

- `AiSRT-v$Version-windows-portable.zip`: lightweight Windows package with source code, the one-click `AISRT.bat` launcher and dependency files.
- `aisrt-$Version-py3-none-any.whl`: Python wheel for users who prefer manual Python installation.
- `SHA256SUMS.txt`: SHA256 checksums for release assets.

### Notes

- To keep the download small, Python, PyTorch/CUDA, model weights and FFmpeg are not bundled in the ZIP.
- After extracting the ZIP, double-click `AISRT.bat` first. The first launch calls `install_runtime.bat` automatically to create `.venv` and install Python dependencies; later launches open the GUI directly.
- When remote model IDs are used, AISRT downloads model weights to the configured Hugging Face cache on first use.
- FFmpeg and ffprobe must be installed separately and available in `PATH`.
