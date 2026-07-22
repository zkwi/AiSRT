from __future__ import annotations

import re


DEFAULT_UI_LANGUAGE = "zh-Hans"
UI_LANGUAGE_OPTIONS = [
    ("zh-Hans", "简体中文"),
    ("zh-Hant", "繁體中文"),
    ("en", "English"),
    ("ja", "日本語"),
    ("ko", "한국어"),
    ("es", "Español"),
]
SUPPORTED_UI_LANGUAGES = {code for code, _label in UI_LANGUAGE_OPTIONS}


def ui_language_from_locale(locale_name: str | None) -> str:
    normalized = (locale_name or "").strip().replace("-", "_").lower()
    language, _separator, region = normalized.partition("_")

    if language == "zh":
        if region in {"tw", "hk", "mo"} or "hant" in normalized:
            return "zh-Hant"
        return "zh-Hans"
    if language in {"en", "ja", "ko", "es"}:
        return language
    return DEFAULT_UI_LANGUAGE


def resolve_initial_ui_language(saved_language: object | None, locale_name: str | None) -> str:
    if isinstance(saved_language, str) and saved_language in SUPPORTED_UI_LANGUAGES:
        return saved_language
    return ui_language_from_locale(locale_name)

TEXT: dict[str, dict[str, str]] = {
    "zh-Hans": {
        "product_name": "AI 大模型字幕助手",
        "product_subtitle": "大模型 ASR 驱动 · 多语言识别 · 精准时间对齐",
        "ui_language_label": "界面语言",
        "ui_language_tooltip": "只切换软件界面文字，不影响识别字幕语言或翻译语言",
        "add_files": "添加文件",
        "translate_srt": "翻译已有 SRT",
        "translate_srt_tooltip": "打开本地 SRT 翻译工具，处理已经生成的字幕文件",
        "start": "开始处理",
        "start_tooltip": "按当前设置处理文件队列；勾选翻译后会同时输出翻译语言字幕",
        "start_with_translation": "识别并翻译",
        "start_with_translation_tooltip": "识别原始字幕后继续输出翻译语言字幕",
        "stop": "停止",
        "open_output_folder": "打开输出文件夹",
        "clear_queue": "清空队列",
        "remove_selected": "移除选中",
        "clear_completed": "清除已完成",
        "retry_failed": "重试失败",
        "queue_title": "文件队列",
        "empty_title": "还没有添加文件",
        "empty_hint": "点击“添加文件”选择多个媒体文件，或直接把文件拖入窗口。",
        "table_file": "文件",
        "table_status": "状态",
        "table_subtitle_dir": "字幕目录",
        "settings_title": "常用设置",
        "advanced_settings": "高级设置",
        "advanced_tooltip": "设备、音频分块、覆盖输出和模型缓存等低频选项",
        "recognition_language": "识别字幕语言",
        "recognition_language_tooltip": "视频或音频里的说话语言；默认自动识别",
        "enable_translation_label": "是否启用翻译",
        "enable_translation": "启用",
        "enable_translation_tooltip": "处理时先生成原始字幕，再输出翻译语言字幕",
        "output_language_tooltip": "启用翻译后生成的字幕语言",
        "profile_label": "运行模式",
        "profile_tooltip": "推荐适合大多数情况，低显存会使用更保守的参数",
        "model_size": "模型尺寸",
        "model_size_tooltip": "1.7B 质量更好；0.6B 更省显存、速度更快",
        "profile_recommended": "推荐",
        "profile_low_vram": "低显存",
        "profile_cpu_slow": "CPU 慢速",
        "advanced_hint": "设备、音频分块和字幕样式属于低频选项，通常保持默认即可。",
        "device": "设备",
        "device_auto": "自动",
        "device_gpu": "优先 GPU",
        "device_cpu": "CPU",
        "device_tooltip": "一般保持自动；只有排查问题时再手动指定设备",
        "audio_chunk": "音频分块",
        "chunk_safe": "稳妥（30 秒）",
        "chunk_recommended": "推荐（45 秒）",
        "chunk_long": "长分块（60 秒）",
        "chunk_tooltip": "只提供常用预设，避免无意义的秒级微调",
        "caption_style": "字幕样式",
        "caption_short": "短句",
        "caption_recommended": "推荐",
        "caption_long": "较长",
        "caption_tooltip": "控制字幕换行倾向；推荐适合大多数电影对白",
        "overwrite": "覆盖已有输出",
        "overwrite_tooltip": "未勾选时如字幕已存在，会在开始处理前询问是否覆盖",
        "local_only": "只使用本地模型缓存",
        "local_only_tooltip": "适合已提前下载模型的情况；勾选后缺失模型不会自动下载，可能导致加载失败",
        "close": "关闭",
        "status_ready": "准备就绪",
        "status_add_files": "请先添加文件",
        "status_ready_with_files": "已添加 {count} 个文件，可以开始处理",
        "status_kept_failed": "已保留 {count} 个失败文件，可重新开始处理",
        "status_processing": "处理中",
        "status_loading_model": "正在加载模型；首次运行可能需要下载模型，请保持网络畅通",
        "status_cancelled": "已取消",
        "status_summary": "完成 {success} 个，失败 {failed} 个，取消 {cancelled} 个",
        "status_done_with_failed": "处理完成，有失败",
        "status_failed_detail": "{failed} 个文件失败，详情见运行日志",
        "status_done": "处理完成",
        "status_open_output": "可以打开输出文件夹查看字幕",
        "status_stopping": "正在停止，当前步骤结束后会退出",
        "log_title": "运行日志",
        "show_technical_log": "显示详细日志",
        "show_technical_log_tooltip": "默认只显示关键进度和问题提示；遇到问题时可勾选查看完整细节",
        "log_placeholder": "处理进度、剩余时间和问题提示会显示在这里。",
        "select_media_files": "选择媒体文件",
        "media_files_filter": "媒体文件 ({extensions});;所有文件 (*)",
        "msg_no_media_title": "没有可处理文件",
        "msg_no_media_body": "没有找到支持的视频或音频文件。",
        "msg_no_failed_title": "没有失败文件",
        "msg_no_failed_body": "当前队列里没有失败文件。",
        "msg_no_files_title": "没有文件",
        "msg_no_files_body": "请先添加要处理的媒体文件。",
        "msg_diagnostics_failed": "环境检查未通过",
        "msg_output_exists": "输出已存在",
        "msg_output_exists_body": "以下字幕文件已存在，是否覆盖？\n{preview}",
        "msg_output_collision": "输出文件名冲突",
        "msg_output_collision_body": "多个输入会写入同一字幕文件。请移除同名文件或调整输出目录：\n{preview}",
        "msg_more_files": "另外 {count} 个文件",
        "msg_finished_title": "处理结束",
        "msg_finished_body": "成功：{success}\n失败：{failed}\n取消：{cancelled}\n可在队列中选择文件后打开输出文件夹。",
        "msg_no_dir_title": "没有目录",
        "msg_no_dir_body": "请先添加文件。",
        "msg_running_title": "正在处理",
        "msg_running_body": "当前任务还在运行。请先点击“停止”，等待当前步骤结束后再关闭。",
        "dialog_ok": "确定",
        "dialog_overwrite": "覆盖",
        "dialog_cancel": "取消",
        "translation_dialog_title": "SRT 字幕翻译",
        "translation_intro": "本地翻译已有 SRT 文件，不会上传字幕；首次加载翻译模型可能需要下载权重。",
        "translation_source": "SRT 文件",
        "translation_source_placeholder": "选择要翻译的 .srt 文件",
        "translation_browse": "选择 SRT",
        "translation_browse_tooltip": "选择已有 SRT 字幕文件",
        "translation_language": "翻译语言",
        "translation_target_tooltip": "选择翻译后的字幕语言",
        "translation_model_mode": "模型模式",
        "translation_model_mode_tooltip": "质量优先更稳但加载较慢；快速轻量适合预览或低显存环境",
        "translation_output": "输出文件",
        "translation_output_placeholder": "自动生成输出路径",
        "translation_start": "开始翻译",
        "translation_start_tooltip": "使用本地模型翻译 SRT 文件",
        "translation_ready": "准备翻译",
        "translation_loading": "正在加载翻译模型",
        "translation_stopping": "正在停止翻译",
        "translation_done": "翻译完成",
        "translation_failed": "翻译失败：{message}",
        "log_translation_failed_kept_original": "翻译失败，已保留原始字幕",
        "translation_select_srt_title": "选择 SRT 文件",
        "translation_missing_source_title": "缺少 SRT 文件",
        "translation_missing_source_body": "请先选择要翻译的 SRT 文件。",
        "translation_model_quality": "质量优先",
        "translation_model_fast": "快速轻量",
        "translation_target_zh": "简体中文",
        "translation_target_zh_hant": "繁體中文",
        "translation_target_en": "英语",
        "translation_target_ja": "日语",
        "translation_target_ko": "韩语",
        "translation_target_fr": "法语",
        "translation_target_de": "德语",
        "translation_target_es": "西班牙语",
        "translation_target_pt": "葡萄牙语",
        "translation_target_ru": "俄语",
        "translation_target_ar": "阿拉伯语",
        "file_status_waiting": "等待",
        "file_status_processing": "处理中",
        "file_status_done": "完成",
        "file_status_failed": "失败，详见日志",
        "file_status_translation_failed": "翻译失败，已保留原字幕",
        "file_status_cancelled": "已取消",
        "file_status_model_failed": "模型加载失败",
        "asr_auto": "自动识别",
        "asr_chinese": "中文",
        "asr_english": "英语",
        "asr_japanese": "日语",
        "asr_korean": "韩语",
        "asr_cantonese": "粤语",
        "asr_spanish": "西班牙语",
        "asr_french": "法语",
        "asr_german": "德语",
        "asr_portuguese": "葡萄牙语",
        "asr_russian": "俄语",
        "asr_arabic": "阿拉伯语",
        "asr_italian": "意大利语",
        "asr_thai": "泰语",
        "asr_vietnamese": "越南语",
        "log_prepare_model": "正在准备识别模型...",
        "log_cached_audio": "正在使用已缓存的音频。",
        "log_audio_ready": "音频准备完成。",
        "log_asr_start": "开始识别字幕。",
        "log_done": "处理结束。",
        "log_start": "开始处理。",
        "log_start_with_translation": "开始识别并翻译。",
        "log_translation_start": "开始翻译字幕。",
        "log_subtitle_done": "字幕生成完成。",
        "log_stop_requested": "已请求停止处理",
        "log_cancelled": "已取消：{message}",
        "log_error": "错误：{message}",
        "log_prepare_models_download_user": "正在准备识别模型；首次运行可能需要下载模型，请保持网络畅通并预留磁盘空间。",
        "log_prepare_translation_model": "正在加载翻译模型；首次运行可能需要下载模型。",
        "log_prepare_models_download": "[INFO] 正在准备模型；首次运行会下载模型，耗时取决于网络和硬盘。",
        "log_audio_extract_wav": "[AUDIO] 提取 16k 单声道 WAV：{name}",
        "log_extract_audio": "正在提取音频：{percent}%",
        "log_recognize": "正在识别字幕：{percent}%",
        "log_recognize_eta": "正在识别字幕：{percent}%（剩余 {remaining}）",
        "log_translate": "正在翻译字幕：{percent}%",
        "log_translate_eta": "正在翻译字幕：{percent}%（剩余 {remaining}）",
        "log_asr_audio_chunks": "[ASR] 音频时长约 {minutes} 分钟，分为 {total} 个识别块",
        "log_asr_chunk_started": "[ASR] {index}/{total} 开始：{start}-{end} 分钟",
        "log_asr_chunk_completed": "[ASR] {index}/{total} 完成，用时 {seconds}s，总进度 {percent}%",
        "log_asr_chunk_completed_eta": "[ASR] {index}/{total} 完成，用时 {seconds}s，总进度 {percent}%，剩余 {remaining}",
        "log_asr_missing_timestamps": "[ASR] {index}/{total} 无时间戳，使用该识别块时间范围生成粗略字幕",
        "log_asr_empty_text": "[ASR] {index}/{total} 无识别文本，跳过字幕生成",
        "progress_cached_audio": "使用缓存音频",
        "progress_audio_ready": "音频准备完成",
        "progress_prepare_asr": "准备识别",
        "progress_done": "完成",
        "progress_asr_done": "识别完成",
        "progress_load_translate_model": "加载翻译模型",
        "progress_translate": "翻译字幕",
        "progress_extract_audio": "提取音频 {percent}%",
        "progress_recognize": "识别字幕 {percent}%",
        "progress_recognize_eta": "识别字幕 {percent}%（剩余 {remaining}）",
        "progress_translate_percent": "翻译字幕 {percent}%",
        "progress_translate_percent_eta": "翻译字幕 {percent}%（剩余 {remaining}）",
        "progress_model_failed": "模型加载失败",
        "progress_cancel_remaining": "已取消后续任务",
        "progress_cancelled": "已取消处理",
        "progress_processing_file": "正在处理 {index}/{total}: {name}",
        "progress_processed_count": "已处理 {index}/{total}",
    },
    "zh-Hant": {
        "product_name": "AI 大模型字幕助手",
        "product_subtitle": "大模型 ASR 驅動 · 多語言辨識 · 精準時間對齊",
        "ui_language_label": "介面語言",
        "ui_language_tooltip": "只切換軟體介面文字，不影響辨識字幕語言或翻譯語言",
        "add_files": "新增檔案",
        "translate_srt": "翻譯既有 SRT",
        "translate_srt_tooltip": "開啟本地 SRT 翻譯工具，處理已生成的字幕檔案",
        "start": "開始處理",
        "start_tooltip": "按目前設定處理檔案佇列；勾選翻譯後會同時輸出翻譯語言字幕",
        "start_with_translation": "辨識並翻譯",
        "start_with_translation_tooltip": "辨識原始字幕後繼續輸出翻譯語言字幕",
        "stop": "停止",
        "open_output_folder": "開啟輸出資料夾",
        "clear_queue": "清空佇列",
        "remove_selected": "移除選取",
        "clear_completed": "清除已完成",
        "retry_failed": "重試失敗",
        "queue_title": "檔案佇列",
        "empty_title": "尚未新增檔案",
        "empty_hint": "點擊「新增檔案」選擇多個媒體檔，或直接把檔案拖入視窗。",
        "table_file": "檔案",
        "table_status": "狀態",
        "table_subtitle_dir": "字幕目錄",
        "settings_title": "常用設定",
        "advanced_settings": "進階設定",
        "advanced_tooltip": "裝置、音訊分塊、覆蓋輸出和模型快取等低頻選項",
        "recognition_language": "辨識字幕語言",
        "recognition_language_tooltip": "影片或音訊裡的說話語言；預設自動辨識",
        "enable_translation_label": "是否啟用翻譯",
        "enable_translation": "啟用",
        "enable_translation_tooltip": "處理時先生成原始字幕，再輸出翻譯語言字幕",
        "output_language_tooltip": "啟用翻譯後生成的字幕語言",
        "profile_label": "執行模式",
        "profile_tooltip": "推薦適合大多數情況，低顯存會使用更保守的參數",
        "model_size": "模型尺寸",
        "model_size_tooltip": "1.7B 品質更好；0.6B 更省顯存、速度更快",
        "profile_recommended": "推薦",
        "profile_low_vram": "低顯存",
        "profile_cpu_slow": "CPU 慢速",
        "advanced_hint": "裝置、音訊分塊和字幕樣式屬於低頻選項，通常保持預設即可。",
        "device": "裝置",
        "device_auto": "自動",
        "device_gpu": "優先 GPU",
        "device_cpu": "CPU",
        "device_tooltip": "一般保持自動；只有排查問題時再手動指定裝置",
        "audio_chunk": "音訊分塊",
        "chunk_safe": "穩妥（30 秒）",
        "chunk_recommended": "推薦（45 秒）",
        "chunk_long": "長分塊（60 秒）",
        "chunk_tooltip": "只提供常用預設，避免無意義的秒級微調",
        "caption_style": "字幕樣式",
        "caption_short": "短句",
        "caption_recommended": "推薦",
        "caption_long": "較長",
        "caption_tooltip": "控制字幕換行傾向；推薦適合大多數電影對白",
        "overwrite": "覆蓋已有輸出",
        "overwrite_tooltip": "未勾選時如字幕已存在，會在開始處理前詢問是否覆蓋",
        "local_only": "只使用本機模型快取",
        "local_only_tooltip": "適合已提前下載模型的情況；勾選後缺失模型不會自動下載，可能導致載入失敗",
        "close": "關閉",
        "status_ready": "準備就緒",
        "status_add_files": "請先新增檔案",
        "status_ready_with_files": "已新增 {count} 個檔案，可以開始處理",
        "status_kept_failed": "已保留 {count} 個失敗檔案，可重新開始處理",
        "status_processing": "處理中",
        "status_loading_model": "正在載入模型；首次執行可能需要下載模型，請保持網路暢通",
        "status_cancelled": "已取消",
        "status_summary": "完成 {success} 個，失敗 {failed} 個，取消 {cancelled} 個",
        "status_done_with_failed": "處理完成，有失敗",
        "status_failed_detail": "{failed} 個檔案失敗，詳情見執行日誌",
        "status_done": "處理完成",
        "status_open_output": "可以開啟輸出資料夾查看字幕",
        "status_stopping": "正在停止，當前步驟結束後會退出",
        "log_title": "執行日誌",
        "show_technical_log": "顯示詳細日誌",
        "show_technical_log_tooltip": "預設只顯示關鍵進度和問題提示；遇到問題時可勾選查看完整細節",
        "log_placeholder": "處理進度、剩餘時間和問題提示會顯示在這裡。",
        "select_media_files": "選擇媒體檔案",
        "media_files_filter": "媒體檔案 ({extensions});;所有檔案 (*)",
        "msg_no_media_title": "沒有可處理檔案",
        "msg_no_media_body": "沒有找到支援的影片或音訊檔案。",
        "msg_no_failed_title": "沒有失敗檔案",
        "msg_no_failed_body": "目前佇列裡沒有失敗檔案。",
        "msg_no_files_title": "沒有檔案",
        "msg_no_files_body": "請先新增要處理的媒體檔案。",
        "msg_diagnostics_failed": "環境檢查未通過",
        "msg_output_exists": "輸出已存在",
        "msg_output_exists_body": "以下字幕檔案已存在，是否覆蓋？\n{preview}",
        "msg_output_collision": "輸出檔名衝突",
        "msg_output_collision_body": "多個輸入會寫入同一字幕檔案。請移除同名檔案或調整輸出目錄：\n{preview}",
        "msg_more_files": "另外 {count} 個檔案",
        "msg_finished_title": "處理結束",
        "msg_finished_body": "成功：{success}\n失敗：{failed}\n取消：{cancelled}\n可在佇列中選擇檔案後開啟輸出資料夾。",
        "msg_no_dir_title": "沒有目錄",
        "msg_no_dir_body": "請先新增檔案。",
        "msg_running_title": "正在處理",
        "msg_running_body": "目前任務還在執行。請先點擊「停止」，等待當前步驟結束後再關閉。",
        "dialog_ok": "確定",
        "dialog_overwrite": "覆蓋",
        "dialog_cancel": "取消",
        "translation_dialog_title": "SRT 字幕翻譯",
        "translation_intro": "本地翻譯已有 SRT 檔案，不會上傳字幕；首次載入翻譯模型可能需要下載權重。",
        "translation_source": "SRT 檔案",
        "translation_source_placeholder": "選擇要翻譯的 .srt 檔案",
        "translation_browse": "選擇 SRT",
        "translation_browse_tooltip": "選擇已有 SRT 字幕檔案",
        "translation_language": "翻譯語言",
        "translation_target_tooltip": "選擇翻譯後的字幕語言",
        "translation_model_mode": "模型模式",
        "translation_model_mode_tooltip": "品質優先更穩但載入較慢；快速輕量適合預覽或低顯存環境",
        "translation_output": "輸出檔案",
        "translation_output_placeholder": "自動生成輸出路徑",
        "translation_start": "開始翻譯",
        "translation_start_tooltip": "使用本地模型翻譯 SRT 檔案",
        "translation_ready": "準備翻譯",
        "translation_loading": "正在載入翻譯模型",
        "translation_stopping": "正在停止翻譯",
        "translation_done": "翻譯完成",
        "translation_failed": "翻譯失敗：{message}",
        "log_translation_failed_kept_original": "翻譯失敗，已保留原始字幕",
        "translation_select_srt_title": "選擇 SRT 檔案",
        "translation_missing_source_title": "缺少 SRT 檔案",
        "translation_missing_source_body": "請先選擇要翻譯的 SRT 檔案。",
        "translation_model_quality": "品質優先",
        "translation_model_fast": "快速輕量",
        "translation_target_zh": "簡體中文",
        "translation_target_zh_hant": "繁體中文",
        "translation_target_en": "英語",
        "translation_target_ja": "日語",
        "translation_target_ko": "韓語",
        "translation_target_fr": "法語",
        "translation_target_de": "德語",
        "translation_target_es": "西班牙語",
        "translation_target_pt": "葡萄牙語",
        "translation_target_ru": "俄語",
        "translation_target_ar": "阿拉伯語",
        "file_status_waiting": "等待",
        "file_status_processing": "處理中",
        "file_status_done": "完成",
        "file_status_failed": "失敗，詳見日誌",
        "file_status_translation_failed": "翻譯失敗，已保留原字幕",
        "file_status_cancelled": "已取消",
        "file_status_model_failed": "模型載入失敗",
        "asr_auto": "自動辨識",
        "asr_chinese": "中文",
        "asr_english": "英語",
        "asr_japanese": "日語",
        "asr_korean": "韓語",
        "asr_cantonese": "粵語",
        "asr_spanish": "西班牙語",
        "asr_french": "法語",
        "asr_german": "德語",
        "asr_portuguese": "葡萄牙語",
        "asr_russian": "俄語",
        "asr_arabic": "阿拉伯語",
        "asr_italian": "義大利語",
        "asr_thai": "泰語",
        "asr_vietnamese": "越南語",
        "log_prepare_model": "正在準備辨識模型...",
        "log_cached_audio": "正在使用已快取的音訊。",
        "log_audio_ready": "音訊準備完成。",
        "log_asr_start": "開始辨識字幕。",
        "log_done": "處理結束。",
        "log_start": "開始處理。",
        "log_start_with_translation": "開始辨識並翻譯。",
        "log_translation_start": "開始翻譯字幕。",
        "log_subtitle_done": "字幕生成完成。",
        "log_stop_requested": "已請求停止處理",
        "log_cancelled": "已取消：{message}",
        "log_error": "錯誤：{message}",
        "log_prepare_models_download_user": "正在準備辨識模型；首次執行可能需要下載模型，請保持網路暢通並預留磁碟空間。",
        "log_prepare_translation_model": "正在載入翻譯模型；首次執行可能需要下載模型。",
        "log_prepare_models_download": "[INFO] 正在準備模型；首次執行會下載模型，耗時取決於網路和硬碟。",
        "log_audio_extract_wav": "[AUDIO] 提取 16k 單聲道 WAV：{name}",
        "log_extract_audio": "正在提取音訊：{percent}%",
        "log_recognize": "正在辨識字幕：{percent}%",
        "log_recognize_eta": "正在辨識字幕：{percent}%（剩餘 {remaining}）",
        "log_translate": "正在翻譯字幕：{percent}%",
        "log_translate_eta": "正在翻譯字幕：{percent}%（剩餘 {remaining}）",
        "log_asr_audio_chunks": "[ASR] 音訊時長約 {minutes} 分鐘，分為 {total} 個辨識塊",
        "log_asr_chunk_started": "[ASR] {index}/{total} 開始：{start}-{end} 分鐘",
        "log_asr_chunk_completed": "[ASR] {index}/{total} 完成，用時 {seconds}s，總進度 {percent}%",
        "log_asr_chunk_completed_eta": "[ASR] {index}/{total} 完成，用時 {seconds}s，總進度 {percent}%，剩餘 {remaining}",
        "log_asr_missing_timestamps": "[ASR] {index}/{total} 無時間戳，使用該辨識塊時間範圍生成粗略字幕",
        "log_asr_empty_text": "[ASR] {index}/{total} 無辨識文本，跳過字幕生成",
        "progress_cached_audio": "使用快取音訊",
        "progress_audio_ready": "音訊準備完成",
        "progress_prepare_asr": "準備辨識",
        "progress_done": "完成",
        "progress_asr_done": "辨識完成",
        "progress_load_translate_model": "載入翻譯模型",
        "progress_translate": "翻譯字幕",
        "progress_extract_audio": "提取音訊 {percent}%",
        "progress_recognize": "辨識字幕 {percent}%",
        "progress_recognize_eta": "辨識字幕 {percent}%（剩餘 {remaining}）",
        "progress_translate_percent": "翻譯字幕 {percent}%",
        "progress_translate_percent_eta": "翻譯字幕 {percent}%（剩餘 {remaining}）",
        "progress_model_failed": "模型載入失敗",
        "progress_cancel_remaining": "已取消後續任務",
        "progress_cancelled": "已取消處理",
        "progress_processing_file": "正在處理 {index}/{total}: {name}",
        "progress_processed_count": "已處理 {index}/{total}",
    },
    "en": {
        "product_name": "AI Subtitle Assistant",
        "product_subtitle": "ASR powered · Multilingual recognition · Precise time alignment",
        "ui_language_label": "UI language",
        "ui_language_tooltip": "Changes only the app interface text, not recognition or translation languages",
        "add_files": "Add Files",
        "translate_srt": "Translate SRT",
        "translate_srt_tooltip": "Open local SRT translation for subtitle files already generated",
        "start": "Start",
        "start_tooltip": "Process the queue with current settings; when translation is enabled, also write translated subtitles",
        "start_with_translation": "Recognize + Translate",
        "start_with_translation_tooltip": "Recognize original subtitles, then write translated subtitles",
        "stop": "Stop",
        "open_output_folder": "Open Subtitle Folder",
        "clear_queue": "Clear Queue",
        "remove_selected": "Remove Selected",
        "clear_completed": "Clear Completed",
        "retry_failed": "Retry Failed",
        "queue_title": "File Queue",
        "empty_title": "No files added",
        "empty_hint": "Click \"Add Files\" to select media files, or drag files into this window.",
        "table_file": "File",
        "table_status": "Status",
        "table_subtitle_dir": "Subtitle Folder",
        "settings_title": "Common Settings",
        "advanced_settings": "Advanced Settings",
        "advanced_tooltip": "Low-frequency options such as device, audio chunking, overwrite behavior, and model cache",
        "recognition_language": "Subtitle source language",
        "recognition_language_tooltip": "Language spoken in the video or audio; keep Auto by default",
        "enable_translation_label": "Enable translation?",
        "enable_translation": "Enable",
        "enable_translation_tooltip": "Write original subtitles first, then output translated subtitles",
        "output_language_tooltip": "Subtitle language used when translation is enabled",
        "profile_label": "Mode",
        "profile_tooltip": "Recommended fits most cases; low VRAM uses safer settings",
        "model_size": "Model Size",
        "model_size_tooltip": "1.7B gives better quality; 0.6B is faster and uses less VRAM",
        "profile_recommended": "Balanced",
        "profile_low_vram": "Low VRAM",
        "profile_cpu_slow": "CPU Slow",
        "advanced_hint": "Device, audio chunking, and subtitle style are low-frequency options. Defaults usually work.",
        "device": "Device",
        "device_auto": "Auto",
        "device_gpu": "Prefer GPU",
        "device_cpu": "CPU",
        "device_tooltip": "Usually keep Auto; only change this when troubleshooting",
        "audio_chunk": "Audio Chunk",
        "chunk_safe": "Stable (30s)",
        "chunk_recommended": "Recommended (45s)",
        "chunk_long": "Long Chunk (60s)",
        "chunk_tooltip": "Common presets only, no second-by-second tuning",
        "caption_style": "Subtitle Style",
        "caption_short": "Short",
        "caption_recommended": "Recommended",
        "caption_long": "Longer",
        "caption_tooltip": "Controls line wrapping; Recommended fits most dialogue",
        "overwrite": "Overwrite existing output",
        "overwrite_tooltip": "When off, the app asks before overwriting existing subtitles",
        "local_only": "Use local model cache only",
        "local_only_tooltip": "Use this only after downloading models first; missing models will not be downloaded and loading may fail",
        "close": "Close",
        "status_ready": "Ready",
        "status_add_files": "Add files to begin",
        "status_ready_with_files": "{count} file(s) added. Ready to start.",
        "status_kept_failed": "Kept {count} failed file(s). Ready to retry.",
        "status_processing": "Processing",
        "status_loading_model": "Loading models. First run may need downloads; keep the network available.",
        "status_cancelled": "Cancelled",
        "status_summary": "Done {success}, failed {failed}, cancelled {cancelled}",
        "status_done_with_failed": "Completed with failures",
        "status_failed_detail": "{failed} file(s) failed. See the log for details.",
        "status_done": "Completed",
        "status_open_output": "Open the subtitle folder to view results",
        "status_stopping": "Stopping after the current step finishes",
        "log_title": "Run Log",
        "show_technical_log": "Show detailed log",
        "show_technical_log_tooltip": "Shows key progress and issue hints by default; enable this when troubleshooting for full details",
        "log_placeholder": "Progress, remaining time, and issue hints will appear here.",
        "select_media_files": "Select Media Files",
        "media_files_filter": "Media files ({extensions});;All files (*)",
        "msg_no_media_title": "No supported files",
        "msg_no_media_body": "No supported video or audio files were found.",
        "msg_no_failed_title": "No failed files",
        "msg_no_failed_body": "There are no failed files in the queue.",
        "msg_no_files_title": "No files",
        "msg_no_files_body": "Add media files before processing.",
        "msg_diagnostics_failed": "Environment check failed",
        "msg_output_exists": "Output already exists",
        "msg_output_exists_body": "These subtitle files already exist. Overwrite them?\n{preview}",
        "msg_output_collision": "Output filename conflict",
        "msg_output_collision_body": "Multiple inputs would write to the same subtitle file. Remove duplicate names or change the output folder:\n{preview}",
        "msg_more_files": "{count} more file(s)",
        "msg_finished_title": "Processing finished",
        "msg_finished_body": "Success: {success}\nFailed: {failed}\nCancelled: {cancelled}\nSelect a file in the queue to open its subtitle folder.",
        "msg_no_dir_title": "No folder",
        "msg_no_dir_body": "Add a file first.",
        "msg_running_title": "Processing",
        "msg_running_body": "A task is still running. Click Stop first, then wait for the current step to finish.",
        "dialog_ok": "OK",
        "dialog_overwrite": "Overwrite",
        "dialog_cancel": "Cancel",
        "translation_dialog_title": "SRT Translation",
        "translation_intro": "Translate SRT files locally without uploading subtitles. First load may download translation model weights.",
        "translation_source": "SRT file",
        "translation_source_placeholder": "Choose the .srt file to translate",
        "translation_browse": "Choose SRT",
        "translation_browse_tooltip": "Choose an existing SRT subtitle file",
        "translation_language": "Translation language",
        "translation_target_tooltip": "Choose the subtitle language after translation",
        "translation_model_mode": "Model mode",
        "translation_model_mode_tooltip": "Quality is steadier but slower to load; Fast is better for previews or lower VRAM",
        "translation_output": "Output file",
        "translation_output_placeholder": "Output path is generated automatically",
        "translation_start": "Start Translation",
        "translation_start_tooltip": "Translate the SRT file with a local model",
        "translation_ready": "Ready to translate",
        "translation_loading": "Loading translation model",
        "translation_stopping": "Stopping translation",
        "translation_done": "Translation complete",
        "translation_failed": "Translation failed: {message}",
        "log_translation_failed_kept_original": "Translation failed; original subtitles kept",
        "translation_select_srt_title": "Choose SRT File",
        "translation_missing_source_title": "Missing SRT file",
        "translation_missing_source_body": "Choose the SRT file to translate first.",
        "translation_model_quality": "Quality",
        "translation_model_fast": "Fast",
        "translation_target_zh": "Simplified Chinese",
        "translation_target_zh_hant": "Traditional Chinese",
        "translation_target_en": "English",
        "translation_target_ja": "Japanese",
        "translation_target_ko": "Korean",
        "translation_target_fr": "French",
        "translation_target_de": "German",
        "translation_target_es": "Spanish",
        "translation_target_pt": "Portuguese",
        "translation_target_ru": "Russian",
        "translation_target_ar": "Arabic",
        "file_status_waiting": "Waiting",
        "file_status_processing": "Processing",
        "file_status_done": "Done",
        "file_status_failed": "Failed, see log",
        "file_status_translation_failed": "Translation failed, original kept",
        "file_status_cancelled": "Cancelled",
        "file_status_model_failed": "Model load failed",
        "asr_auto": "Auto",
        "asr_chinese": "Chinese",
        "asr_english": "English",
        "asr_japanese": "Japanese",
        "asr_korean": "Korean",
        "asr_cantonese": "Cantonese",
        "asr_spanish": "Spanish",
        "asr_french": "French",
        "asr_german": "German",
        "asr_portuguese": "Portuguese",
        "asr_russian": "Russian",
        "asr_arabic": "Arabic",
        "asr_italian": "Italian",
        "asr_thai": "Thai",
        "asr_vietnamese": "Vietnamese",
        "log_prepare_model": "Preparing recognition model...",
        "log_cached_audio": "Using cached audio.",
        "log_audio_ready": "Audio is ready.",
        "log_asr_start": "Starting subtitle recognition.",
        "log_done": "Processing finished.",
        "log_start": "Processing started.",
        "log_start_with_translation": "Recognition and translation started.",
        "log_translation_start": "Translation started.",
        "log_subtitle_done": "Subtitle generated.",
        "log_stop_requested": "Stop requested",
        "log_cancelled": "Cancelled: {message}",
        "log_error": "Error: {message}",
        "log_prepare_models_download_user": "Preparing recognition models. First run may download model files, so keep the network available and leave enough disk space.",
        "log_prepare_translation_model": "Loading translation model. First run may download model files.",
        "log_prepare_models_download": "[INFO] Preparing models. First run may download models; time depends on network and disk speed.",
        "log_audio_extract_wav": "[AUDIO] Extracting 16k mono WAV: {name}",
        "log_extract_audio": "Extracting audio: {percent}%",
        "log_recognize": "Recognizing subtitles: {percent}%",
        "log_recognize_eta": "Recognizing subtitles: {percent}% ({remaining} remaining)",
        "log_translate": "Translating subtitles: {percent}%",
        "log_translate_eta": "Translating subtitles: {percent}% ({remaining} remaining)",
        "log_asr_audio_chunks": "[ASR] Audio duration about {minutes} min; split into {total} recognition chunks",
        "log_asr_chunk_started": "[ASR] {index}/{total} started: {start}-{end} min",
        "log_asr_chunk_completed": "[ASR] {index}/{total} completed in {seconds}s; overall progress {percent}%",
        "log_asr_chunk_completed_eta": "[ASR] {index}/{total} completed in {seconds}s; overall progress {percent}%; {remaining} remaining",
        "log_asr_missing_timestamps": "[ASR] {index}/{total} has no timestamps; using the chunk time range for rough subtitles",
        "log_asr_empty_text": "[ASR] {index}/{total} has no recognized text; skipping subtitle generation",
        "progress_cached_audio": "Using cached audio",
        "progress_audio_ready": "Audio ready",
        "progress_prepare_asr": "Preparing recognition",
        "progress_done": "Done",
        "progress_asr_done": "Recognition complete",
        "progress_load_translate_model": "Loading translation model",
        "progress_translate": "Translating subtitles",
        "progress_extract_audio": "Extracting audio {percent}%",
        "progress_recognize": "Recognizing subtitles {percent}%",
        "progress_recognize_eta": "Recognizing subtitles {percent}% ({remaining} remaining)",
        "progress_translate_percent": "Translating subtitles {percent}%",
        "progress_translate_percent_eta": "Translating subtitles {percent}% ({remaining} remaining)",
        "progress_model_failed": "Model load failed",
        "progress_cancel_remaining": "Cancelled remaining tasks",
        "progress_cancelled": "Processing cancelled",
        "progress_processing_file": "Processing {index}/{total}: {name}",
        "progress_processed_count": "Processed {index}/{total}",
    },
}

EXTRA_UI_TEXT: dict[str, dict[str, str]] = {
    "ja": {
        "product_name": "AI 字幕アシスタント",
        "product_subtitle": "大規模 ASR 駆動 · 多言語認識 · 正確な時間合わせ",
        "ui_language_label": "表示言語",
        "ui_language_tooltip": "アプリの表示文言だけを切り替えます。認識言語や翻訳言語には影響しません",
        "add_files": "ファイルを追加",
        "translate_srt": "既存 SRT を翻訳",
        "translate_srt_tooltip": "生成済み字幕ファイルをローカルで翻訳します",
        "start": "開始",
        "start_tooltip": "現在の設定でキューを処理します。翻訳を有効にすると翻訳字幕も出力します",
        "start_with_translation": "認識して翻訳",
        "start_with_translation_tooltip": "元字幕を認識したあと、翻訳字幕を出力します",
        "stop": "停止",
        "open_output_folder": "字幕フォルダーを開く",
        "clear_queue": "キューを空にする",
        "remove_selected": "選択を削除",
        "clear_completed": "完了を削除",
        "retry_failed": "失敗を再試行",
        "queue_title": "ファイルキュー",
        "empty_title": "ファイルが追加されていません",
        "empty_hint": "「ファイルを追加」をクリックするか、ここへファイルをドラッグしてください。",
        "table_file": "ファイル",
        "table_status": "状態",
        "table_subtitle_dir": "字幕フォルダー",
        "settings_title": "基本設定",
        "advanced_settings": "詳細設定",
        "advanced_tooltip": "デバイス、音声分割、上書き、モデルキャッシュなどの低頻度設定",
        "recognition_language": "字幕の音声言語",
        "recognition_language_tooltip": "動画や音声で話されている言語。通常は自動のままで構いません",
        "enable_translation_label": "翻訳を有効化",
        "enable_translation": "有効",
        "enable_translation_tooltip": "元字幕を書き出したあと、翻訳字幕を出力します",
        "output_language_tooltip": "翻訳を有効にしたときの字幕言語",
        "profile_label": "モード",
        "profile_tooltip": "推奨はほとんどのケース向け。低 VRAM はより安全な設定を使います",
        "model_size": "モデルサイズ",
        "model_size_tooltip": "1.7B は品質優先、0.6B は高速で VRAM 使用量が少なめです",
        "profile_recommended": "推奨",
        "profile_low_vram": "低 VRAM",
        "profile_cpu_slow": "CPU 低速",
        "advanced_hint": "デバイス、音声分割、字幕スタイルは低頻度設定です。通常は既定値で十分です。",
        "device": "デバイス",
        "device_auto": "自動",
        "device_gpu": "GPU 優先",
        "device_cpu": "CPU",
        "audio_chunk": "音声分割",
        "chunk_safe": "安定 (30 秒)",
        "chunk_recommended": "推奨 (45 秒)",
        "chunk_long": "長め (60 秒)",
        "caption_style": "字幕スタイル",
        "caption_short": "短め",
        "caption_recommended": "推奨",
        "caption_long": "長め",
        "overwrite": "既存出力を上書き",
        "local_only": "ローカルモデルキャッシュのみ使用",
        "local_only_tooltip": "事前にモデルをダウンロード済みの場合のみ使用してください。モデルが無い場合は読み込みに失敗します",
        "status_ready": "準備完了",
        "status_add_files": "ファイルを追加してください",
        "status_ready_with_files": "{count} 件のファイルを追加しました。開始できます。",
        "status_kept_failed": "{count} 件の失敗ファイルを残しました。再試行できます。",
        "status_processing": "処理中",
        "status_loading_model": "モデルを読み込み中です。初回はダウンロードが必要な場合があります。",
        "status_cancelled": "キャンセル済み",
        "status_summary": "完了 {success}、失敗 {failed}、キャンセル {cancelled}",
        "status_done_with_failed": "一部失敗して完了",
        "status_failed_detail": "{failed} 件のファイルが失敗しました。ログを確認してください。",
        "status_done": "完了",
        "status_open_output": "字幕フォルダーで結果を確認できます",
        "status_stopping": "現在の処理が終わり次第停止します",
        "log_title": "実行ログ",
        "show_technical_log": "詳細ログを表示",
        "show_technical_log_tooltip": "通常は主要な進捗と問題だけを表示します。問題調査時は詳細を表示できます",
        "log_placeholder": "進捗、残り時間、問題のヒントがここに表示されます。",
        "select_media_files": "メディアファイルを選択",
        "media_files_filter": "メディアファイル ({extensions});;すべてのファイル (*)",
        "msg_no_media_title": "処理できるファイルがありません",
        "msg_no_media_body": "対応している動画または音声ファイルが見つかりません。",
        "msg_no_failed_title": "失敗ファイルはありません",
        "msg_no_failed_body": "キューに失敗したファイルはありません。",
        "msg_no_files_title": "ファイルがありません",
        "msg_no_files_body": "処理するメディアファイルを追加してください。",
        "msg_diagnostics_failed": "環境チェックに失敗しました",
        "msg_output_exists": "出力が既に存在します",
        "msg_output_exists_body": "次の字幕ファイルは既に存在します。上書きしますか？\n{preview}",
        "msg_output_collision": "出力ファイル名が重複しています",
        "msg_output_collision_body": "複数の入力が同じ字幕ファイルに書き込まれます。同名ファイルを削除するか、出力先を変更してください：\n{preview}",
        "msg_more_files": "ほか {count} 件",
        "msg_finished_title": "処理終了",
        "msg_finished_body": "成功: {success}\n失敗: {failed}\nキャンセル: {cancelled}\nキューでファイルを選択して字幕フォルダーを開けます。",
        "msg_no_dir_title": "フォルダーがありません",
        "msg_no_dir_body": "先にファイルを追加してください。",
        "msg_running_title": "処理中",
        "msg_running_body": "タスクがまだ実行中です。先に停止し、現在の処理が終わるまで待ってください。",
        "dialog_ok": "OK",
        "dialog_overwrite": "上書き",
        "dialog_cancel": "キャンセル",
        "translation_dialog_title": "SRT 字幕翻訳",
        "translation_intro": "SRT をローカルで翻訳します。字幕はアップロードされません。初回は翻訳モデルの重みをダウンロードする場合があります。",
        "translation_source": "SRT ファイル",
        "translation_source_placeholder": "翻訳する .srt ファイルを選択",
        "translation_browse": "SRT を選択",
        "translation_browse_tooltip": "既存の SRT 字幕ファイルを選択します",
        "translation_language": "翻訳言語",
        "translation_target_tooltip": "翻訳後の字幕言語を選択します",
        "translation_model_mode": "モデルモード",
        "translation_model_mode_tooltip": "品質優先は安定しますが読み込みが遅めです。高速はプレビューや低 VRAM に向きます",
        "translation_output": "出力ファイル",
        "translation_output_placeholder": "出力先は自動生成されます",
        "translation_start": "翻訳開始",
        "translation_start_tooltip": "ローカルモデルで SRT を翻訳します",
        "translation_ready": "翻訳準備完了",
        "translation_loading": "翻訳モデルを読み込み中",
        "translation_stopping": "翻訳を停止中",
        "translation_done": "翻訳完了",
        "translation_failed": "翻訳失敗: {message}",
        "log_translation_failed_kept_original": "翻訳に失敗しました。元字幕は保持されています",
        "file_status_waiting": "待機中",
        "file_status_processing": "処理中",
        "file_status_done": "完了",
        "file_status_failed": "失敗。ログを確認してください",
        "file_status_translation_failed": "翻訳失敗、元字幕は保持",
        "file_status_cancelled": "キャンセル済み",
        "file_status_model_failed": "モデル読み込み失敗",
        "asr_auto": "自動",
        "asr_chinese": "中国語",
        "asr_english": "英語",
        "asr_japanese": "日本語",
        "asr_korean": "韓国語",
        "asr_spanish": "スペイン語",
        "asr_french": "フランス語",
        "asr_german": "ドイツ語",
        "asr_portuguese": "ポルトガル語",
        "asr_russian": "ロシア語",
        "asr_arabic": "アラビア語",
        "translation_target_zh": "簡体字中国語",
        "translation_target_zh_hant": "繁体字中国語",
        "translation_target_en": "英語",
        "translation_target_ja": "日本語",
        "translation_target_ko": "韓国語",
        "translation_target_fr": "フランス語",
        "translation_target_de": "ドイツ語",
        "translation_target_es": "スペイン語",
        "translation_target_pt": "ポルトガル語",
        "translation_target_ru": "ロシア語",
        "translation_target_ar": "アラビア語",
        "translation_model_quality": "品質優先",
        "translation_model_fast": "高速",
        "log_start": "処理を開始しました。",
        "log_start_with_translation": "認識と翻訳を開始しました。",
        "log_translation_start": "字幕翻訳を開始しました。",
        "log_subtitle_done": "字幕生成が完了しました。",
        "log_done": "処理が終了しました。",
        "log_prepare_model": "認識モデルを準備中...",
        "log_prepare_models_download_user": "認識モデルを準備中です。初回はモデルファイルのダウンロードが必要な場合があります。",
        "log_prepare_translation_model": "翻訳モデルを読み込み中です。初回はモデルファイルをダウンロードする場合があります。",
        "log_extract_audio": "音声を抽出中: {percent}%",
        "log_recognize": "字幕を認識中: {percent}%",
        "log_recognize_eta": "字幕を認識中: {percent}% (残り {remaining})",
        "log_translate": "字幕を翻訳中: {percent}%",
        "log_translate_eta": "字幕を翻訳中: {percent}% (残り {remaining})",
        "progress_model_failed": "モデル読み込み失敗",
    },
    "ko": {
        "product_name": "AI 자막 도우미",
        "product_subtitle": "대형 ASR 기반 · 다국어 인식 · 정확한 시간 정렬",
        "ui_language_label": "화면 언어",
        "ui_language_tooltip": "앱 화면 문구만 바꾸며 인식 언어와 번역 언어에는 영향을 주지 않습니다",
        "add_files": "파일 추가",
        "translate_srt": "기존 SRT 번역",
        "translate_srt_tooltip": "이미 생성된 자막 파일을 로컬에서 번역합니다",
        "start": "시작",
        "start_tooltip": "현재 설정으로 대기열을 처리합니다. 번역을 켜면 번역 자막도 출력합니다",
        "start_with_translation": "인식 후 번역",
        "start_with_translation_tooltip": "원본 자막을 인식한 뒤 번역 자막을 출력합니다",
        "stop": "중지",
        "open_output_folder": "자막 폴더 열기",
        "clear_queue": "대기열 비우기",
        "remove_selected": "선택 항목 제거",
        "clear_completed": "완료 항목 제거",
        "retry_failed": "실패 재시도",
        "queue_title": "파일 대기열",
        "empty_title": "추가된 파일이 없습니다",
        "empty_hint": "파일 추가를 누르거나 파일을 이 창으로 끌어오세요.",
        "table_file": "파일",
        "table_status": "상태",
        "table_subtitle_dir": "자막 폴더",
        "settings_title": "기본 설정",
        "advanced_settings": "상세 설정",
        "advanced_tooltip": "장치, 오디오 분할, 덮어쓰기, 모델 캐시 등 낮은 빈도의 설정",
        "recognition_language": "자막 원본 언어",
        "recognition_language_tooltip": "영상이나 음성에서 말하는 언어입니다. 보통 자동으로 둡니다",
        "enable_translation_label": "번역 사용",
        "enable_translation": "사용",
        "enable_translation_tooltip": "원본 자막을 먼저 저장한 뒤 번역 자막을 출력합니다",
        "output_language_tooltip": "번역을 켰을 때 출력할 자막 언어",
        "profile_label": "모드",
        "profile_tooltip": "추천은 대부분의 경우에 적합합니다. 낮은 VRAM은 더 보수적인 설정을 사용합니다",
        "model_size": "모델 크기",
        "model_size_tooltip": "1.7B는 품질이 좋고, 0.6B는 빠르며 VRAM을 덜 사용합니다",
        "profile_recommended": "추천",
        "profile_low_vram": "낮은 VRAM",
        "profile_cpu_slow": "CPU 저속",
        "advanced_hint": "장치, 오디오 분할, 자막 스타일은 자주 바꾸지 않는 설정입니다. 보통 기본값이면 충분합니다.",
        "device": "장치",
        "device_auto": "자동",
        "device_gpu": "GPU 우선",
        "device_cpu": "CPU",
        "audio_chunk": "오디오 분할",
        "chunk_safe": "안정 (30초)",
        "chunk_recommended": "추천 (45초)",
        "chunk_long": "긴 분할 (60초)",
        "caption_style": "자막 스타일",
        "caption_short": "짧게",
        "caption_recommended": "추천",
        "caption_long": "길게",
        "overwrite": "기존 출력 덮어쓰기",
        "local_only": "로컬 모델 캐시만 사용",
        "local_only_tooltip": "모델을 미리 내려받은 경우에만 사용하세요. 모델이 없으면 로딩에 실패할 수 있습니다",
        "status_ready": "준비됨",
        "status_add_files": "파일을 추가하세요",
        "status_ready_with_files": "{count}개 파일이 추가되었습니다. 시작할 수 있습니다.",
        "status_processing": "처리 중",
        "status_loading_model": "모델을 불러오는 중입니다. 첫 실행에는 다운로드가 필요할 수 있습니다.",
        "status_done": "완료",
        "status_done_with_failed": "일부 실패로 완료",
        "status_failed_detail": "{failed}개 파일이 실패했습니다. 로그를 확인하세요.",
        "log_title": "실행 로그",
        "show_technical_log": "상세 로그 표시",
        "show_technical_log_tooltip": "기본으로 주요 진행과 문제 힌트만 표시합니다. 문제 해결 시 상세 정보를 볼 수 있습니다",
        "log_placeholder": "진행 상황, 남은 시간, 문제 힌트가 여기에 표시됩니다.",
        "select_media_files": "미디어 파일 선택",
        "msg_no_files_title": "파일 없음",
        "msg_no_files_body": "처리할 미디어 파일을 먼저 추가하세요.",
        "msg_diagnostics_failed": "환경 점검 실패",
        "msg_output_exists": "출력이 이미 있습니다",
        "msg_output_exists_body": "다음 자막 파일이 이미 있습니다. 덮어쓸까요?\n{preview}",
        "msg_output_collision": "출력 파일 이름 충돌",
        "msg_output_collision_body": "여러 입력이 같은 자막 파일에 기록됩니다. 중복 이름을 제거하거나 출력 폴더를 변경하세요:\n{preview}",
        "dialog_overwrite": "덮어쓰기",
        "dialog_cancel": "취소",
        "translation_dialog_title": "SRT 자막 번역",
        "translation_intro": "SRT 파일을 로컬에서 번역하며 자막을 업로드하지 않습니다. 첫 로딩에는 번역 모델 가중치를 다운로드할 수 있습니다.",
        "translation_language": "번역 언어",
        "translation_start": "번역 시작",
        "translation_loading": "번역 모델을 불러오는 중",
        "translation_done": "번역 완료",
        "translation_failed": "번역 실패: {message}",
        "file_status_waiting": "대기",
        "file_status_processing": "처리 중",
        "file_status_done": "완료",
        "file_status_failed": "실패, 로그 확인",
        "file_status_translation_failed": "번역 실패, 원본 유지",
        "file_status_cancelled": "취소됨",
        "file_status_model_failed": "모델 로딩 실패",
        "asr_auto": "자동",
        "asr_chinese": "중국어",
        "asr_english": "영어",
        "asr_japanese": "일본어",
        "asr_korean": "한국어",
        "asr_spanish": "스페인어",
        "asr_french": "프랑스어",
        "asr_german": "독일어",
        "asr_portuguese": "포르투갈어",
        "asr_russian": "러시아어",
        "asr_arabic": "아랍어",
        "translation_target_zh": "간체 중국어",
        "translation_target_zh_hant": "번체 중국어",
        "translation_target_en": "영어",
        "translation_target_ja": "일본어",
        "translation_target_ko": "한국어",
        "translation_target_fr": "프랑스어",
        "translation_target_de": "독일어",
        "translation_target_es": "스페인어",
        "translation_target_pt": "포르투갈어",
        "translation_target_ru": "러시아어",
        "translation_target_ar": "아랍어",
        "translation_model_quality": "품질 우선",
        "translation_model_fast": "빠른 모드",
        "log_start": "처리를 시작했습니다.",
        "log_start_with_translation": "인식 및 번역을 시작했습니다.",
        "log_translation_start": "자막 번역을 시작했습니다.",
        "log_subtitle_done": "자막 생성이 완료되었습니다.",
        "log_prepare_models_download_user": "인식 모델을 준비 중입니다. 첫 실행에는 모델 파일 다운로드가 필요할 수 있습니다.",
        "log_prepare_translation_model": "번역 모델을 불러오는 중입니다. 첫 실행에는 모델 파일 다운로드가 필요할 수 있습니다.",
        "log_extract_audio": "오디오 추출 중: {percent}%",
        "log_recognize": "자막 인식 중: {percent}%",
        "log_recognize_eta": "자막 인식 중: {percent}% (남은 시간 {remaining})",
        "log_translate": "자막 번역 중: {percent}%",
        "log_translate_eta": "자막 번역 중: {percent}% (남은 시간 {remaining})",
        "progress_model_failed": "모델 로딩 실패",
    },
    "es": {
        "product_name": "Asistente de Subtítulos IA",
        "product_subtitle": "ASR local · Reconocimiento multilingüe · Tiempos precisos",
        "ui_language_label": "Idioma de la interfaz",
        "ui_language_tooltip": "Cambia solo los textos de la app, no los idiomas de reconocimiento ni traducción",
        "add_files": "Añadir",
        "translate_srt": "Traducir SRT",
        "translate_srt_tooltip": "Traduce localmente archivos de subtítulos ya generados",
        "start": "Iniciar",
        "start_tooltip": "Procesa la cola con la configuración actual; si la traducción está activa, también genera subtítulos traducidos",
        "start_with_translation": "Reconocer y traducir",
        "start_with_translation_tooltip": "Reconoce los subtítulos originales y luego genera subtítulos traducidos",
        "stop": "Detener",
        "open_output_folder": "Abrir carpeta de subtítulos",
        "clear_queue": "Vaciar cola",
        "remove_selected": "Quitar selección",
        "clear_completed": "Quitar completados",
        "retry_failed": "Reintentar fallidos",
        "queue_title": "Cola de archivos",
        "empty_title": "No hay archivos añadidos",
        "empty_hint": "Pulsa \"Añadir archivos\" o arrastra archivos a esta ventana.",
        "table_file": "Archivo",
        "table_status": "Estado",
        "table_subtitle_dir": "Carpeta de subtítulos",
        "settings_title": "Ajustes comunes",
        "advanced_settings": "Ajustes avanzados",
        "advanced_tooltip": "Opciones poco frecuentes: dispositivo, fragmentos de audio, sobrescritura y caché de modelos",
        "recognition_language": "Idioma de origen",
        "recognition_language_tooltip": "Idioma hablado en el vídeo o audio; normalmente deja Auto",
        "enable_translation_label": "Activar traducción",
        "enable_translation": "Activar",
        "enable_translation_tooltip": "Guarda primero los subtítulos originales y luego genera los traducidos",
        "output_language_tooltip": "Idioma de subtítulos cuando la traducción está activada",
        "profile_label": "Modo",
        "profile_tooltip": "Recomendado sirve para la mayoría; baja VRAM usa ajustes más seguros",
        "model_size": "Tamaño del modelo",
        "model_size_tooltip": "1.7B ofrece mejor calidad; 0.6B es más rápido y usa menos VRAM",
        "profile_recommended": "Recomendado",
        "profile_low_vram": "Baja VRAM",
        "profile_cpu_slow": "CPU lento",
        "advanced_hint": "Dispositivo, fragmentos de audio y estilo de subtítulos son opciones poco frecuentes. Los valores por defecto suelen bastar.",
        "device": "Dispositivo",
        "device_auto": "Auto",
        "device_gpu": "Preferir GPU",
        "device_cpu": "CPU",
        "audio_chunk": "Fragmento de audio",
        "chunk_safe": "Estable (30 s)",
        "chunk_recommended": "Recomendado (45 s)",
        "chunk_long": "Largo (60 s)",
        "caption_style": "Estilo de subtítulos",
        "caption_short": "Corto",
        "caption_recommended": "Recomendado",
        "caption_long": "Más largo",
        "overwrite": "Sobrescribir salida existente",
        "local_only": "Usar solo caché local de modelos",
        "local_only_tooltip": "Úsalo solo si ya descargaste los modelos; si falta alguno, la carga puede fallar",
        "status_ready": "Listo",
        "status_add_files": "Añade archivos para empezar",
        "status_ready_with_files": "{count} archivo(s) añadido(s). Listo para iniciar.",
        "status_processing": "Procesando",
        "status_loading_model": "Cargando modelos. La primera ejecución puede requerir descargas.",
        "status_done": "Completado",
        "status_done_with_failed": "Completado con fallos",
        "status_failed_detail": "{failed} archivo(s) fallaron. Consulta el registro.",
        "log_title": "Registro",
        "show_technical_log": "Mostrar registro detallado",
        "show_technical_log_tooltip": "Muestra progreso clave y avisos por defecto; actívalo para ver detalles al investigar problemas",
        "log_placeholder": "Aquí aparecerán el progreso, tiempo restante y avisos de problemas.",
        "select_media_files": "Seleccionar archivos multimedia",
        "msg_no_files_title": "Sin archivos",
        "msg_no_files_body": "Añade archivos multimedia antes de procesar.",
        "msg_diagnostics_failed": "Falló la comprobación del entorno",
        "msg_output_exists": "La salida ya existe",
        "msg_output_exists_body": "Estos archivos de subtítulos ya existen. ¿Sobrescribirlos?\n{preview}",
        "msg_output_collision": "Conflicto de nombres de salida",
        "msg_output_collision_body": "Varias entradas escribirían en el mismo archivo de subtítulos. Elimina nombres duplicados o cambia la carpeta de salida:\n{preview}",
        "dialog_overwrite": "Sobrescribir",
        "dialog_cancel": "Cancelar",
        "translation_dialog_title": "Traducción SRT",
        "translation_intro": "Traduce archivos SRT localmente sin subir subtítulos. La primera carga puede descargar pesos del modelo de traducción.",
        "translation_language": "Idioma de traducción",
        "translation_start": "Iniciar traducción",
        "translation_loading": "Cargando modelo de traducción",
        "translation_done": "Traducción completada",
        "translation_failed": "Traducción fallida: {message}",
        "file_status_waiting": "En espera",
        "file_status_processing": "Procesando",
        "file_status_done": "Hecho",
        "file_status_failed": "Falló, consulta el registro",
        "file_status_translation_failed": "Traducción fallida, original conservado",
        "file_status_cancelled": "Cancelado",
        "file_status_model_failed": "Error al cargar modelo",
        "asr_auto": "Auto",
        "asr_chinese": "Chino",
        "asr_english": "Inglés",
        "asr_japanese": "Japonés",
        "asr_korean": "Coreano",
        "asr_spanish": "Español",
        "asr_french": "Francés",
        "asr_german": "Alemán",
        "asr_portuguese": "Portugués",
        "asr_russian": "Ruso",
        "asr_arabic": "Árabe",
        "translation_target_zh": "Chino simplificado",
        "translation_target_zh_hant": "Chino tradicional",
        "translation_target_en": "Inglés",
        "translation_target_ja": "Japonés",
        "translation_target_ko": "Coreano",
        "translation_target_fr": "Francés",
        "translation_target_de": "Alemán",
        "translation_target_es": "Español",
        "translation_target_pt": "Portugués",
        "translation_target_ru": "Ruso",
        "translation_target_ar": "Árabe",
        "translation_model_quality": "Calidad",
        "translation_model_fast": "Rápido",
        "log_start": "Procesamiento iniciado.",
        "log_start_with_translation": "Reconocimiento y traducción iniciados.",
        "log_translation_start": "Traducción de subtítulos iniciada.",
        "log_subtitle_done": "Subtítulos generados.",
        "log_prepare_models_download_user": "Preparando modelos de reconocimiento. La primera ejecución puede descargar archivos de modelo.",
        "log_prepare_translation_model": "Cargando modelo de traducción. La primera ejecución puede descargar archivos de modelo.",
        "log_extract_audio": "Extrayendo audio: {percent}%",
        "log_recognize": "Reconociendo subtítulos: {percent}%",
        "log_recognize_eta": "Reconociendo subtítulos: {percent}% ({remaining} restante)",
        "log_translate": "Traduciendo subtítulos: {percent}%",
        "log_translate_eta": "Traduciendo subtítulos: {percent}% ({remaining} restante)",
        "progress_model_failed": "Error al cargar modelo",
    },
}

for language, overrides in EXTRA_UI_TEXT.items():
    TEXT[language] = {**TEXT["en"], **overrides}

AUDIO_PROGRESS_RE = re.compile(r"^\[AUDIO\]\s+(\d+)%")
ASR_PROGRESS_RE = re.compile(r"总进度\s+(\d+)%")
REMAINING_TIME_RE = re.compile(r"剩余\s+(\d+:\d{2})")
MODEL_DOWNLOAD_INFO_RE = re.compile(r"^\[INFO\]\s*正在准备模型；首次运行会下载模型，耗时取决于网络和硬盘。$")
AUDIO_EXTRACT_WAV_RE = re.compile(r"^\[AUDIO\]\s*提取 16k 单声道 WAV:\s*(.+)$")
ASR_AUDIO_CHUNKS_RE = re.compile(r"^\[ASR\]\s*音频时长约\s*([0-9.]+)\s*分钟，分为\s*(\d+)\s*个识别块")
ASR_CHUNK_STARTED_RE = re.compile(r"^\[ASR\]\s*(\d+)/(\d+)\s*开始\s*([0-9.]+)-([0-9.]+)\s*分钟")
ASR_CHUNK_COMPLETED_RE = re.compile(r"^\[ASR\]\s*(\d+)/(\d+)\s*完成，用时\s*([0-9.]+)s，总进度\s*(\d+)%(?:[，,]\s*剩余\s*(\d+:\d{2}))?")
ASR_MISSING_TIMESTAMPS_RE = re.compile(r"^\[ASR\]\s*(\d+)/(\d+)\s*无时间戳，使用该识别块时间范围生成粗略字幕")
ASR_EMPTY_TEXT_RE = re.compile(r"^\[ASR\]\s*(\d+)/(\d+)\s*无识别文本，跳过字幕生成")
ERROR_DETAIL_TEXT = {
    "没有找到或无法使用 FFmpeg。请先安装 FFmpeg，并确认 ffmpeg 和 ffprobe 可以在命令行中直接运行。": {
        "zh-Hant": "沒有找到或無法使用 FFmpeg。請先安裝 FFmpeg，並確認 ffmpeg 和 ffprobe 可以在命令列中直接執行。",
        "en": "FFmpeg is missing or unavailable. Install FFmpeg and make sure ffmpeg and ffprobe can run from the command line.",
    },
    "没有找到 ffprobe。请检查 FFmpeg 是否完整安装，并确认它在 PATH 中。": {
        "zh-Hant": "沒有找到 ffprobe。請檢查 FFmpeg 是否完整安裝，並確認它在 PATH 中。",
        "en": "ffprobe was not found. Check that FFmpeg is fully installed and available in PATH.",
    },
    "没有检测到 CUDA。可以改用 CPU 慢速模式，或安装 CUDA 版 PyTorch 后重试。": {
        "zh-Hant": "沒有偵測到 CUDA。可以改用 CPU 慢速模式，或安裝 CUDA 版 PyTorch 後重試。",
        "en": "CUDA was not detected. Use CPU Slow mode, or install the CUDA build of PyTorch and retry.",
    },
    "显存不足。建议使用“低显存”运行模式，或切换到 0.6B 模型后重试。": {
        "zh-Hant": "顯存不足。建議使用「低顯存」執行模式，或切換到 0.6B 模型後重試。",
        "en": "Not enough VRAM. Use Low VRAM mode, or switch to the 0.6B model and retry.",
    },
    "本地没有找到模型文件。请取消“只使用本地模型缓存”，或先把模型下载到本地。": {
        "zh-Hant": "本機沒有找到模型檔案。請取消「只使用本機模型快取」，或先把模型下載到本機。",
        "en": "Local model files were not found. Turn off \"Use local model cache only\", or download the models first.",
    },
    "模型下载失败。请检查网络或 Hugging Face 访问是否可用；也可以提前下载模型后勾选“只使用本地模型缓存”。": {
        "zh-Hant": "模型下載失敗。請檢查網路或 Hugging Face 存取是否可用；也可以提前下載模型後勾選「只使用本機模型快取」。",
        "en": "Model download failed. Check network or Hugging Face access, or download the models first and enable \"Use local model cache only\".",
    },
    "模型访问受限。请确认模型 ID 正确、已同意模型协议，或已登录 Hugging Face。": {
        "zh-Hant": "模型存取受限。請確認模型 ID 正確、已同意模型協議，或已登入 Hugging Face。",
        "en": "Model access is restricted. Check the model ID, accept the model terms, or sign in to Hugging Face.",
    },
    "没有写入权限。请换一个输出目录，或确认当前目录允许写入。": {
        "zh-Hant": "沒有寫入權限。請換一個輸出目錄，或確認目前目錄允許寫入。",
        "en": "No write permission. Choose another subtitle folder, or make sure the current folder is writable.",
    },
    "磁盘空间不足。请清理空间后重试，模型缓存和临时音频都会占用较多空间。": {
        "zh-Hant": "磁碟空間不足。請清理空間後重試，模型快取和臨時音訊都會占用較多空間。",
        "en": "Not enough disk space. Free up space and retry. Model cache and temporary audio can use significant storage.",
    },
}


def tr(language: str, key: str, **values: object) -> str:
    bundle = TEXT.get(language, TEXT[DEFAULT_UI_LANGUAGE])
    text = bundle.get(key, TEXT[DEFAULT_UI_LANGUAGE].get(key, key))
    return text.format(**values)


def format_file_count(language: str, count: int) -> str:
    if language == "en":
        return f"{count} {'file' if count == 1 else 'files'}"
    if language == "zh-Hant":
        return f"{count} 個檔案"
    if language == "ja":
        return f"{count} 件"
    if language == "ko":
        return f"{count}개 파일"
    if language == "es":
        return f"{count} archivo" if count == 1 else f"{count} archivos"
    return f"{count} 个文件"


def format_diagnostics_for_ui(results: list[object], language: str) -> str:
    labels = {
        "ok": "OK",
        "warn": "WARN",
        "error": "ERROR",
        "info": "INFO",
    }
    lines = []
    for result in results:
        status = getattr(result, "status", "info")
        message = getattr(result, "message", "")
        lines.append(f"[{labels.get(status, str(status).upper())}] {_diagnostic_message(result, language)}")
    return "\n".join(lines)


def _diagnostic_message(result: object, language: str) -> str:
    name = getattr(result, "name", "")
    status = getattr(result, "status", "")
    message = getattr(result, "message", "")
    if language == "zh-Hans":
        return message

    if name in {"ffmpeg", "ffprobe"}:
        label = "FFmpeg" if name == "ffmpeg" else "ffprobe"
        if status == "ok":
            path = _suffix_after(message, ": ")
            if language == "zh-Hant":
                return f"{label} 可用：{path}"
            return f"{label} is available: {path}"
        if language == "zh-Hant":
            return f"沒有找到 {label}，請先安裝 FFmpeg 並確認 {name} 在 PATH 中。"
        return f"{label} was not found. Install FFmpeg and make sure {name} is in PATH."

    if name == "torch":
        error = _suffix_after(message, ": ")
        if language == "zh-Hant":
            return f"PyTorch 無法匯入：{error}"
        return f"PyTorch could not be imported: {error}"

    if name == "cuda":
        version_match = re.search(r"PyTorch\s+([^，,]+)", message)
        version = version_match.group(1) if version_match else "unknown"
        if status == "ok":
            device = _suffix_after(message, ": ")
            if language == "zh-Hant":
                return f"PyTorch {version}，CUDA 可用：{device}"
            return f"PyTorch {version}. CUDA available: {device}"
        if language == "zh-Hant":
            return f"PyTorch {version}，沒有偵測到 CUDA；可以執行 CPU 模式，但會很慢。"
        return f"PyTorch {version}. CUDA was not detected; CPU mode is available but slow."

    if name == "output":
        path = _suffix_after(message, ": ")
        if "上级目录不存在" in message:
            return f"輸出目錄的上層目錄不存在：{path}" if language == "zh-Hant" else f"Parent folder does not exist: {path}"
        if "上级路径不是目录" in message:
            return f"輸出目錄的上層路徑不是資料夾：{path}" if language == "zh-Hant" else f"Parent path is not a folder: {path}"
        if "不可写" in message:
            return f"輸出目錄不可寫入：{path}" if language == "zh-Hant" else f"Subtitle folder is not writable: {path}"
        return f"輸出目錄可寫：{path}" if language == "zh-Hant" else f"Subtitle folder is writable: {path}"

    if name == "cache":
        path = _suffix_after(message, ": ")
        if status == "ok":
            return f"模型快取目錄：{path}" if language == "zh-Hant" else f"Model cache folder: {path}"
        if language == "zh-Hant":
            return f"模型快取目錄尚不存在，首次執行會建立並下載模型：{path}"
        return f"Model cache folder does not exist yet. It will be created on first run: {path}"

    return message


def _suffix_after(text: str, separator: str) -> str:
    return text.rsplit(separator, 1)[-1] if separator in text else text


def user_log_text(message: str, language: str) -> str | None:
    if MODEL_DOWNLOAD_INFO_RE.search(message):
        return tr(language, "log_prepare_models_download_user")
    if message.startswith("[LOAD] Translate"):
        return tr(language, "log_prepare_translation_model")
    if message.startswith("[LOAD] ASR"):
        return tr(language, "log_prepare_model")
    if message.startswith("[LOAD]"):
        return None
    if "[AUDIO] 使用缓存音频" in message:
        return tr(language, "log_cached_audio")
    if "[AUDIO] 完成" in message:
        return tr(language, "log_audio_ready")
    if "[ASR local]" in message:
        return tr(language, "log_asr_start")
    if message.startswith("[OK]"):
        return tr(language, "log_subtitle_done")
    if message.startswith("[TRANSLATE OK]"):
        return tr(language, "translation_done")
    if message.startswith("[DONE]"):
        return tr(language, "log_done")
    if message.startswith("[START]"):
        if "翻译字幕" in message or "翻譯字幕" in message:
            return tr(language, "log_translation_start")
        if "含翻译" in message or "含翻譯" in message or "识别并翻译" in message or "辨識並翻譯" in message:
            return tr(language, "log_start_with_translation")
        return tr(language, "log_start")
    if message.startswith("[CANCEL]"):
        return tr(language, "log_cancelled", message=_localized_log_detail(message.replace("[CANCEL]", "", 1), language))
    if message.startswith("[ERROR]"):
        return tr(language, "log_error", message=_localized_log_detail(message.replace("[ERROR]", "", 1), language))

    audio_match = AUDIO_PROGRESS_RE.search(message)
    if audio_match:
        return tr(language, "log_extract_audio", percent=audio_match.group(1))

    if message.startswith("[TRANSLATE]"):
        translate_match = ASR_PROGRESS_RE.search(message)
        if translate_match:
            remaining_match = REMAINING_TIME_RE.search(message)
            if remaining_match:
                return tr(language, "log_translate_eta", percent=translate_match.group(1), remaining=remaining_match.group(1))
            return tr(language, "log_translate", percent=translate_match.group(1))

    asr_match = ASR_PROGRESS_RE.search(message)
    if asr_match:
        remaining_match = REMAINING_TIME_RE.search(message)
        if remaining_match:
            return tr(language, "log_recognize_eta", percent=asr_match.group(1), remaining=remaining_match.group(1))
        return tr(language, "log_recognize", percent=asr_match.group(1))

    return None


def technical_log_text(message: str, language: str) -> str | None:
    detailed = _localized_technical_log_detail(message, language)
    if detailed:
        return detailed

    friendly = user_log_text(message, language)
    if friendly:
        return friendly

    return message


def _localized_technical_log_detail(message: str, language: str) -> str | None:
    if MODEL_DOWNLOAD_INFO_RE.search(message):
        return tr(language, "log_prepare_models_download")

    audio_extract_match = AUDIO_EXTRACT_WAV_RE.search(message)
    if audio_extract_match:
        return tr(language, "log_audio_extract_wav", name=audio_extract_match.group(1))

    audio_chunks_match = ASR_AUDIO_CHUNKS_RE.search(message)
    if audio_chunks_match:
        minutes, total = audio_chunks_match.groups()
        return tr(language, "log_asr_audio_chunks", minutes=minutes, total=total)

    chunk_completed_match = ASR_CHUNK_COMPLETED_RE.search(message)
    if chunk_completed_match:
        index, total, seconds, percent, remaining = chunk_completed_match.groups()
        if remaining:
            return tr(
                language,
                "log_asr_chunk_completed_eta",
                index=index,
                total=total,
                seconds=seconds,
                percent=percent,
                remaining=remaining,
            )
        return tr(
            language,
            "log_asr_chunk_completed",
            index=index,
            total=total,
            seconds=seconds,
            percent=percent,
        )

    chunk_started_match = ASR_CHUNK_STARTED_RE.search(message)
    if chunk_started_match:
        index, total, start, end = chunk_started_match.groups()
        return tr(
            language,
            "log_asr_chunk_started",
            index=index,
            total=total,
            start=start,
            end=end,
        )

    missing_timestamps_match = ASR_MISSING_TIMESTAMPS_RE.search(message)
    if missing_timestamps_match:
        index, total = missing_timestamps_match.groups()
        return tr(language, "log_asr_missing_timestamps", index=index, total=total)

    empty_text_match = ASR_EMPTY_TEXT_RE.search(message)
    if empty_text_match:
        index, total = empty_text_match.groups()
        return tr(language, "log_asr_empty_text", index=index, total=total)

    if message.startswith("[LOAD]"):
        return message

    return None


def _localized_log_detail(detail: str, language: str) -> str:
    detail = detail.strip()
    prefix, separator, tail = detail.partition(": ")
    if separator:
        localized_tail = _localized_log_detail(tail, language)
        if localized_tail != tail:
            if prefix == "模型加载失败":
                prefix = tr(language, "progress_model_failed")
            elif prefix == "翻译失败，已保留原始字幕":
                prefix = tr(language, "log_translation_failed_kept_original")
            return f"{prefix}: {localized_tail}"
        if prefix == "翻译失败，已保留原始字幕":
            return f"{tr(language, 'log_translation_failed_kept_original')}: {localized_tail}"
    if detail == "已请求停止处理":
        return tr(language, "log_stop_requested")
    if detail == "模型加载失败":
        return tr(language, "progress_model_failed")
    if detail.startswith("模型加载失败:"):
        return detail.replace("模型加载失败", tr(language, "progress_model_failed"), 1)
    if detail == "翻译失败，已保留原始字幕":
        return tr(language, "log_translation_failed_kept_original")
    localized = ERROR_DETAIL_TEXT.get(detail, {}).get(language)
    if not localized and language not in {"zh-Hans", "zh-Hant"}:
        localized = ERROR_DETAIL_TEXT.get(detail, {}).get("en")
    if localized:
        return localized
    return detail
