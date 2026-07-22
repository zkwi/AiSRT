from argparse import Namespace
from pathlib import Path

import pytest

from aisrt import cli as cli_module
from aisrt.cli import process_one
from aisrt.translate_cli import main as translate_main


VALID_SRT = "1\n00:00:00,000 --> 00:00:01,000\nHello.\n"


def test_output_plan_rejects_same_stem_sources_before_model_load(tmp_path: Path) -> None:
    from aisrt.output_planner import OutputPlanError, build_output_plan

    first = tmp_path / "first" / "movie.mp4"
    second = tmp_path / "second" / "movie.mkv"
    output_dir = tmp_path / "subtitles"

    with pytest.raises(OutputPlanError) as exc_info:
        build_output_plan([first, second], output_dir)

    assert exc_info.value.collisions[0].target == output_dir / "movie.srt"
    assert {exc_info.value.collisions[0].first_source, exc_info.value.collisions[0].second_source} == {
        first,
        second,
    }


def test_output_plan_uses_case_insensitive_windows_keys(tmp_path: Path) -> None:
    from aisrt.output_planner import OutputPlanError, build_output_plan

    first = tmp_path / "first" / "Movie.mp4"
    second = tmp_path / "second" / "movie.mkv"

    with pytest.raises(OutputPlanError):
        build_output_plan([first, second], tmp_path / "subtitles")


def test_output_plan_includes_preview_and_translation_targets(tmp_path: Path) -> None:
    from aisrt.output_planner import build_output_plan

    media = tmp_path / "movie.mp4"

    job = build_output_plan([media], None, translation_target_language="简体中文")[0]

    assert job.targets == (
        tmp_path / "movie.srt",
        tmp_path / "movie.zh.srt",
        tmp_path / "movie.preview.srt",
    )


def test_processing_never_deletes_user_owned_txt_or_raw_srt(monkeypatch, tmp_path: Path) -> None:
    media = tmp_path / "movie.mp4"
    media.write_bytes(b"input")
    raw_srt = tmp_path / "movie.raw.srt"
    text_note = tmp_path / "movie.txt"
    raw_srt.write_text("user raw subtitle", encoding="utf-8")
    text_note.write_text("user note", encoding="utf-8")

    monkeypatch.setattr(cli_module, "prepare_audio_for_asr", lambda *_args, **_kwargs: tmp_path / "audio.wav")
    monkeypatch.setattr(
        cli_module,
        "transcribe_to_srt_text",
        lambda **_kwargs: ("English", "Hello.", VALID_SRT),
    )

    process_one(
        model=object(),
        media_path=media,
        out_dir=tmp_path,
        audio_cache_dir=tmp_path,
        context=None,
        language="English",
        max_line_chars=40,
        max_caption_chars=80,
        chunk_seconds=45,
    )

    assert raw_srt.read_text(encoding="utf-8") == "user raw subtitle"
    assert text_note.read_text(encoding="utf-8") == "user note"


def test_invalid_srt_does_not_create_or_modify_output(tmp_path: Path) -> None:
    source = tmp_path / "invalid.srt"
    output = tmp_path / "invalid.zh.srt"
    source.write_text("not an srt", encoding="utf-8")
    output.write_text("existing output", encoding="utf-8")

    exit_code = translate_main(
        [str(source), "--output", str(output), "--overwrite"],
        translator=lambda _prompt: "",
    )

    assert exit_code == 1
    assert output.read_text(encoding="utf-8") == "existing output"


def test_partially_invalid_srt_is_rejected_without_modifying_output(tmp_path: Path) -> None:
    source = tmp_path / "partial.srt"
    output = tmp_path / "partial.zh.srt"
    source.write_text(f"{VALID_SRT}\nbroken block\n", encoding="utf-8")
    output.write_text("existing output", encoding="utf-8")

    exit_code = translate_main(
        [str(source), "--output", str(output), "--overwrite"],
        translator=lambda _prompt: "1\t你好。",
    )

    assert exit_code == 1
    assert output.read_text(encoding="utf-8") == "existing output"


def test_translation_refuses_input_equal_output_without_in_place(tmp_path: Path) -> None:
    source = tmp_path / "sample.srt"
    source.write_text(VALID_SRT, encoding="utf-8")

    exit_code = translate_main(
        [str(source), "--output", str(source), "--overwrite"],
        translator=lambda _prompt: "1\t你好。",
    )

    assert exit_code == 1
    assert source.read_text(encoding="utf-8") == VALID_SRT


def test_atomic_write_preserves_existing_file_when_replace_fails(monkeypatch, tmp_path: Path) -> None:
    from aisrt import file_store

    output = tmp_path / "movie.srt"
    output.write_text("existing output", encoding="utf-8")

    def fail_replace(_source: Path, _target: Path) -> None:
        raise OSError("replace failed")

    monkeypatch.setattr(file_store.os, "replace", fail_replace)

    with pytest.raises(OSError, match="replace failed"):
        file_store.atomic_write_text(output, "new output")

    assert output.read_text(encoding="utf-8") == "existing output"
    assert list(tmp_path.glob("*.tmp")) == []


def test_invalid_asr_result_does_not_modify_existing_output(monkeypatch, tmp_path: Path) -> None:
    media = tmp_path / "movie.mp4"
    media.write_bytes(b"input")
    output = tmp_path / "movie.srt"
    output.write_text("existing output", encoding="utf-8")

    monkeypatch.setattr(cli_module, "prepare_audio_for_asr", lambda *_args, **_kwargs: tmp_path / "audio.wav")
    monkeypatch.setattr(
        cli_module,
        "transcribe_to_srt_text",
        lambda **_kwargs: ("English", "", ""),
    )

    with pytest.raises(ValueError, match="字幕"):
        process_one(
            model=object(),
            media_path=media,
            out_dir=tmp_path,
            audio_cache_dir=tmp_path,
            context=None,
            language="English",
            max_line_chars=40,
            max_caption_chars=80,
            chunk_seconds=45,
        )

    assert output.read_text(encoding="utf-8") == "existing output"
