# Changelog

All notable changes to this project will be documented in this file.

This project follows a simple changelog style for now: group user-visible changes under the next unreleased version, then move them under a dated version when publishing a release.

## Unreleased

## 0.1.5 - 2026-07-22

- Added a unified output plan that rejects batch-internal filename collisions before loading models, including final, translated, and preview subtitles.
- Stopped deleting same-stem `.txt` and `.raw.srt` files that may belong to users or other tools.
- Made final, translated, and preview subtitle writes atomic so failed replacements preserve existing files.
- Reject invalid, partially malformed, empty, or input-equals-output SRT translation jobs without creating or truncating output files.
- Added safety regression coverage for collision detection, file ownership, strict SRT validation, and failed atomic replacements.

## 0.1.4 - 2026-05-21

- Added live preview subtitles during ASR processing through `movie.preview.srt`, then rewrote the final `movie.srt` after full post-processing.
- Improved the README and English README for first-time users, GitHub discoverability, clearer setup steps, preview subtitle behavior, and release package expectations.
- Refreshed Chinese and English GUI screenshots without local private paths.
- Added a one-click `AISRT.bat` launcher to the Windows portable ZIP while keeping the package lightweight by not bundling Python, PyTorch/CUDA, FFmpeg, model weights, caches, media, subtitles, or logs.
- Hardened portable packaging checks so release ZIPs must include the launcher, bilingual README files, support docs, required runtime scripts, and no forbidden runtime artifacts.
- Packaged the refreshed GUI SVG icon set and tightened GUI tests around the updated assets.

## 0.1.3 - 2026-05-06

- Lowered the default ASR `max_new_tokens` limit from 2048 to 1536 after local sample testing, keeping the stable 1.7B model, 45-second chunks and batch size 1 defaults.
- Documented the ASR token limit in the Chinese and English README files and added tests covering the CLI and GUI defaults.

## 0.1.2 - 2026-05-05

- Integrated translation into the main GUI processing flow with an enable-translation checkbox and target-language field.
- Added a local SRT translation CLI and GUI dialog for translating existing subtitle files.
- Improved the GUI translation-enabled processing flow so original ASR subtitles are kept when local translation loading or translation fails.
- Optimized README and docs Wiki copy for GitHub searchability around local AI subtitle generation, SRT translation, GUI, and CLI workflows.
- Improved translation progress and completion messages in the GUI, plus localized target-language suffix handling and package metadata.
- Clarified GUI language controls as UI language, subtitle source language, and translation language; made translation language selectors dropdown-only and removed the confusing context field from the main window.
- Added estimated remaining time to ASR and translation progress output in `minutes:seconds` format.
- Renamed the translation-enabled primary action to "Recognize + Translate" and tightened common-settings label spacing.
- Expanded UI copy presets to Simplified Chinese, Traditional Chinese, English, Japanese, Korean, and Spanish; the GUI now follows the system language by default unless the user changes it.
- Renamed "technical log" to "detailed log" and improved user-facing error hints for model download, CUDA/GPU, FFmpeg, permissions, and disk-space failures.
- Added bilingual README preview screenshots and refreshed release documentation.

## 0.1.1 - 2026-05-01

- Added GitHub community files, issue and pull request templates, lightweight CI and Dependabot configuration.
- Split the default CUDA PyTorch requirements into a shared requirements file for runtime and development installs.
- Strengthened open-source hygiene checks for required community files, private data patterns and Markdown links.
- Removed the README screenshot reference because runtime screenshots are intentionally ignored before release.
- Added a UTF-8 bilingual release notes template for GitHub Releases.

## 0.1.0 - 2026-04-30

- Renamed the Python package to `aisrt`.
- Added open-source hygiene checks for private paths, stale project names and ignored artifacts.
- Improved GUI layout and moved per-file progress into the queue status column.
- Added lightweight Windows portable packaging tooling, an optional PyInstaller spec and release asset checks.
