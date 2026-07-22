from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from collections.abc import Sequence


LANGUAGE_SUFFIX_ALIASES = {
    "simplified chinese": "zh",
    "chinese": "zh",
    "简体": "zh",
    "简体中文": "zh",
    "简體中文": "zh",
    "中文": "zh",
    "traditional chinese": "zh-Hant",
    "繁体": "zh-Hant",
    "繁體": "zh-Hant",
    "繁体中文": "zh-Hant",
    "繁體中文": "zh-Hant",
    "english": "en",
    "英语": "en",
    "英語": "en",
    "japanese": "ja",
    "日语": "ja",
    "日語": "ja",
    "日本语": "ja",
    "日本語": "ja",
    "korean": "ko",
    "韩语": "ko",
    "韓語": "ko",
    "한국어": "ko",
    "french": "fr",
    "français": "fr",
    "法语": "fr",
    "法語": "fr",
    "german": "de",
    "deutsch": "de",
    "德语": "de",
    "德語": "de",
    "spanish": "es",
    "español": "es",
    "西班牙语": "es",
    "西班牙語": "es",
    "portuguese": "pt",
    "português": "pt",
    "葡萄牙语": "pt",
    "葡萄牙語": "pt",
    "russian": "ru",
    "русский": "ru",
    "俄语": "ru",
    "俄語": "ru",
    "arabic": "ar",
    "العربية": "ar",
    "阿拉伯语": "ar",
    "阿拉伯語": "ar",
}


def language_suffix(target_language: str) -> str:
    normalized = target_language.strip().lower()
    if normalized in LANGUAGE_SUFFIX_ALIASES:
        return LANGUAGE_SUFFIX_ALIASES[normalized]
    safe = "".join(char for char in normalized if char.isascii() and char.isalnum())
    return safe or "translated"


def default_output_path(input_path: Path, target_language: str) -> Path:
    return input_path.with_name(f"{input_path.stem}.{language_suffix(target_language)}.srt")


def windows_normalized_path_key(path: Path) -> str:
    """按 AISRT 的 Windows 发布目标规范化路径键。"""
    return str(path.expanduser().resolve()).replace("/", "\\").casefold()


@dataclass(frozen=True)
class OutputJob:
    source: Path
    output_dir: Path
    primary_srt: Path
    translated_srt: Path | None
    preview_srt: Path

    @property
    def targets(self) -> tuple[Path, ...]:
        return tuple(
            path
            for path in (self.primary_srt, self.translated_srt, self.preview_srt)
            if path is not None
        )


@dataclass(frozen=True)
class OutputCollision:
    first_source: Path
    second_source: Path
    target: Path


class OutputPlanError(ValueError):
    def __init__(self, collisions: Sequence[OutputCollision]) -> None:
        self.collisions = tuple(collisions)
        details = "\n".join(
            f"  - {collision.target}\n"
            f"    {collision.first_source}\n"
            f"    {collision.second_source}"
            for collision in self.collisions
        )
        super().__init__(f"多个输入会写入同一字幕文件，请移除同名文件或调整输出目录：\n{details}")


def make_output_job(
    source: Path,
    output_dir: Path,
    translation_target_language: str | None = None,
) -> OutputJob:
    primary_srt = output_dir / f"{source.stem}.srt"
    translated_srt = (
        default_output_path(primary_srt, translation_target_language)
        if translation_target_language
        else None
    )
    return OutputJob(
        source=source,
        output_dir=output_dir,
        primary_srt=primary_srt,
        translated_srt=translated_srt,
        preview_srt=output_dir / f"{source.stem}.preview.srt",
    )


def build_output_plan(
    files: Sequence[Path],
    out_dir: str | Path | None,
    translation_target_language: str | None = None,
) -> list[OutputJob]:
    fixed_out_dir = Path(out_dir).expanduser().resolve() if out_dir is not None else None
    jobs = [
        make_output_job(
            source,
            fixed_out_dir or source.parent,
            translation_target_language=translation_target_language,
        )
        for source in files
    ]

    owners: dict[str, tuple[Path, Path]] = {}
    collisions: list[OutputCollision] = []
    for job in jobs:
        for target in job.targets:
            key = windows_normalized_path_key(target)
            previous = owners.get(key)
            if previous is not None and previous[0] != job.source:
                collisions.append(
                    OutputCollision(
                        first_source=previous[0],
                        second_source=job.source,
                        target=previous[1],
                    )
                )
                continue
            owners[key] = (job.source, target)

    if collisions:
        raise OutputPlanError(collisions)
    return jobs
