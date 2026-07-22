from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path
import sys

from .file_store import atomic_write_text
from .local_translate import (
    DEFAULT_CONTEXT_SIZE,
    DEFAULT_TARGET_LANGUAGE,
    DEFAULT_TRANSLATION_CHUNK_SIZE,
    TARGET_LANGUAGE_OPTIONS,
    Translator,
    load_translation_model,
    make_model_translator,
    resolve_translation_model,
    translate_srt_text,
)
from .output_planner import default_output_path, windows_normalized_path_key
from .postprocess import require_valid_srt
from .user_messages import friendly_error_message


def positive_int(value: str) -> int:
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("必须是正整数")
    return number


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-sub-translate",
        description="使用本地 HY-MT 大模型翻译 SRT 字幕。",
    )
    parser.add_argument("input", help="待翻译的 .srt 文件")
    parser.add_argument("--to", dest="target_language", default=DEFAULT_TARGET_LANGUAGE, help="翻译语言，默认简体中文")
    parser.add_argument("--output", help="输出 SRT 路径，默认在原文件旁生成翻译语言后缀")
    parser.add_argument("--overwrite", action="store_true", help="覆盖已有输出")
    parser.add_argument(
        "--model-mode",
        choices=["quality", "fast"],
        default="quality",
        help="翻译模型模式：quality 使用官方模型，fast 使用轻量量化模型",
    )
    parser.add_argument("--model", help="自定义翻译模型路径或 Hugging Face ID；设置后覆盖 --model-mode")
    parser.add_argument("--chunk-size", type=positive_int, default=DEFAULT_TRANSLATION_CHUNK_SIZE, help="每轮翻译的字幕条数")
    parser.add_argument("--context-size", type=positive_int, default=DEFAULT_CONTEXT_SIZE, help="传给下一轮的上下文条数")
    parser.add_argument("--device", default="auto", help="推理设备：auto、cuda:0 或 cpu，默认 auto")
    parser.add_argument("--dtype", choices=["auto", "bfloat16", "float16", "float32"], default="auto", help="模型 dtype，默认 auto")
    parser.add_argument("--max-new-tokens", type=positive_int, default=2048, help="每轮翻译最大生成 token 数")
    parser.add_argument("--local-files-only", action="store_true", help="只使用本地已下载模型，不联网下载权重")
    return parser


def ensure_srt_input(input_path: Path) -> None:
    if not input_path.exists() or not input_path.is_file():
        raise FileNotFoundError(f"找不到 SRT 文件: {input_path}")
    if input_path.suffix.lower() != ".srt":
        raise ValueError(f"只支持 .srt 文件: {input_path}")


def ensure_output_can_be_written(output_path: Path, overwrite: bool, input_path: Path | None = None) -> None:
    if input_path is not None and windows_normalized_path_key(output_path) == windows_normalized_path_key(input_path):
        raise ValueError("输出路径不能与输入 SRT 相同；请使用不同的输出文件。")
    if output_path.exists() and not overwrite:
        raise FileExistsError(f"输出已存在，请加 --overwrite: {output_path}")


def run_translation(args: argparse.Namespace, translator: Translator | None = None) -> Path:
    input_path = Path(args.input).expanduser().resolve()
    ensure_srt_input(input_path)
    output_path = Path(args.output).expanduser().resolve() if args.output else default_output_path(input_path, args.target_language)
    ensure_output_can_be_written(output_path, overwrite=args.overwrite, input_path=input_path)
    source = input_path.read_text(encoding="utf-8-sig")
    require_valid_srt(source)

    if translator is None:
        model_id = resolve_translation_model(args.model_mode, args.model)
        print(f"[LOAD] Translate={model_id}")
        runtime = load_translation_model(
            model_id=model_id,
            device=args.device,
            dtype=args.dtype,
            local_files_only=args.local_files_only,
        )
        translator = make_model_translator(runtime, max_new_tokens=args.max_new_tokens)

    translated = translate_srt_text(
        source,
        target_language=args.target_language,
        translator=translator,
        chunk_size=args.chunk_size,
        context_size=args.context_size,
        progress=print,
    )
    require_valid_srt(translated)
    atomic_write_text(output_path, translated)
    print(f"[OK] {output_path}")
    return output_path


def main(argv: Sequence[str] | None = None, translator: Translator | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(sys.argv[1:] if argv is None else argv))

    try:
        run_translation(args, translator=translator)
    except Exception as exc:
        print(f"错误: {friendly_error_message(exc)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
