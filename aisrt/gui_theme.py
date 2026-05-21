from __future__ import annotations

from pathlib import Path


CHEVRON_DOWN_ICON_PATH = Path(__file__).with_name("assets") / "icons" / "chevron_down.svg"
CHECK_WHITE_ICON_PATH = Path(__file__).with_name("assets") / "icons" / "check-white.svg"


APP_QSS = """
QWidget {
    font-family: "Microsoft YaHei", "PingFang SC", "Segoe UI", sans-serif;
    color: #0F172A;
    background: transparent;
}

#RootWidget {
    background-color: #F8FAFC;
}

#RootWidget QLabel,
#RootWidget QPushButton,
#RootWidget QToolButton,
#RootWidget QLineEdit,
#RootWidget QComboBox,
#RootWidget QTableWidget,
#RootWidget QHeaderView::section,
#RootWidget QPlainTextEdit,
#RootWidget QCheckBox {
    font-size: 14pt;
}

QLabel#WindowTitle {
    font-size: 18pt;
    font-weight: 600;
    color: #0F172A;
}

QLabel#WindowSubtitle,
QLabel#HintText {
    color: #64748B;
}

QLabel#SectionTitle {
    font-size: 16pt;
    font-weight: 600;
    color: #0F172A;
}

QLabel#HeaderFieldLabel {
    color: #64748B;
    font-size: 12pt;
}

QLabel#MutedText {
    color: #64748B;
}

QFrame[role="card"] {
    background-color: #FFFFFF;
    border: 1px solid #E5EAF2;
    border-radius: 16px;
}

QFrame#HeaderPanel {
    background-color: #F8FAFC;
    border: none;
}

QLabel#AppLogo {
    color: #FFFFFF;
    background-color: #2563EB;
    border-radius: 16px;
    font-size: 18pt;
    font-weight: 700;
}

QLabel#SectionIcon,
QLabel#EmptyIllustration {
    background-color: transparent;
}

QPushButton,
QToolButton {
    min-height: 44px;
    padding: 0 16px;
    border-radius: 10px;
    font-weight: 500;
    color: #0F172A;
    background-color: #FFFFFF;
    border: 1px solid #D8DEE8;
}

QPushButton[variant="primary"],
QToolButton[variant="primary"] {
    color: #FFFFFF;
    background-color: #2563EB;
    border: 1px solid #2563EB;
}

QPushButton#EmptyAddFilesButton {
    min-width: 144px;
}

QPushButton[variant="primary"]:hover,
QToolButton[variant="primary"]:hover {
    background-color: #1D4ED8;
    border-color: #1D4ED8;
}

QPushButton[variant="primary"]:pressed,
QToolButton[variant="primary"]:pressed {
    background-color: #1E40AF;
    border-color: #1E40AF;
}

QPushButton[variant="accent"],
QToolButton[variant="accent"] {
    color: #2563EB;
    background-color: #FFFFFF;
    border: 1px solid #2563EB;
}

QPushButton[variant="accent"]:hover,
QToolButton[variant="accent"]:hover {
    color: #1D4ED8;
    background-color: #EFF6FF;
    border-color: #1D4ED8;
}

QPushButton[variant="accent"]:pressed,
QToolButton[variant="accent"]:pressed {
    color: #FFFFFF;
    background-color: #2563EB;
    border-color: #2563EB;
}

QPushButton[variant="secondary"],
QToolButton[variant="secondary"] {
    color: #0F172A;
    background-color: #FFFFFF;
    border: 1px solid #D8DEE8;
}

QPushButton[variant="secondary"]:hover,
QToolButton[variant="secondary"]:hover {
    background-color: #F9FAFB;
    border-color: #CBD5E1;
}

QPushButton[variant="secondary"]:pressed,
QToolButton[variant="secondary"]:pressed {
    background-color: #EEF2F7;
    border-color: #B8C4D8;
}

QPushButton[variant="danger"] {
    color: #FFFFFF;
    background-color: #EF4444;
    border: 1px solid #EF4444;
}

QPushButton[variant="danger"]:hover {
    background-color: #F87171;
    border-color: #F87171;
}

QPushButton[variant="danger"]:pressed {
    background-color: #DC2626;
    border-color: #DC2626;
}

QPushButton#StopButton {
    min-width: 92px;
    padding: 0 14px;
}

QPushButton[variant="ghost"],
QToolButton[variant="ghost"] {
    color: #334155;
    background-color: transparent;
    border: 1px solid transparent;
}

QPushButton[variant="ghost"]:hover,
QToolButton[variant="ghost"]:hover {
    background-color: #F8FAFC;
    border-color: #E5EAF2;
}

QToolButton[variant="ghost"]:checked {
    color: #2563EB;
    background-color: #EFF6FF;
    border-color: #BFDBFE;
}

QPushButton:focus,
QToolButton:focus {
    border: 1px solid #2563EB;
}

QPushButton:disabled,
QToolButton:disabled {
    color: #94A3B8;
    background-color: #F1F5F9;
    border-color: #E5E7EB;
}

QLineEdit,
QComboBox {
    min-height: 44px;
    border: 1px solid #D8DEE8;
    border-radius: 10px;
    background-color: #FFFFFF;
    color: #0F172A;
}

QLineEdit {
    padding: 0 12px;
}

QComboBox {
    padding: 0 36px 0 12px;
}

QLineEdit:hover,
QComboBox:hover {
    border-color: #CBD5E1;
}

QLineEdit:focus,
QComboBox:focus {
    border: 1px solid #2563EB;
}

QLineEdit:disabled,
QComboBox:disabled {
    color: #94A3B8;
    background-color: #F1F5F9;
    border-color: #E5E7EB;
}

QLabel:disabled,
QCheckBox:disabled {
    color: #94A3B8;
}

QComboBox::drop-down {
    width: 34px;
    border: none;
    subcontrol-origin: padding;
    subcontrol-position: top right;
}

QComboBox::down-arrow {
    image: url("__CHEVRON_DOWN_ICON__");
    width: 16px;
    height: 16px;
}

QComboBox::down-arrow:on {
    top: 1px;
}

QFrame#QueueTableFrame {
    background-color: #FFFFFF;
    border: 1px solid #D8DEE8;
    border-radius: 12px;
}

QTableWidget#QueueTable {
    background-color: transparent;
    border: none;
    border-radius: 0;
    gridline-color: transparent;
    show-decoration-selected: 0;
    selection-background-color: transparent;
    selection-color: #0F172A;
    outline: none;
}

QTableWidget#QueueTable::item {
    padding: 0 10px;
    border-bottom: 1px solid #F0F2F5;
}

QTableWidget#QueueTable::item:hover {
    background-color: #F8FAFF;
}

QTableWidget::item:selected,
QTableWidget#QueueTable::item:selected {
    color: #0F172A;
    background-color: transparent;
    border-top: 1px solid #D8E4FF;
    border-bottom: 1px solid #D8E4FF;
}

QWidget#QueueStatusWidget {
    background-color: transparent;
}

QLabel#QueueStatusIcon {
    border-radius: 5px;
    background-color: #94A3B8;
}

QLabel#QueueStatusIcon[state="file_status_processing"] {
    background-color: #2563EB;
}

QLabel#QueueStatusIcon[state="file_status_done"] {
    background-color: #10B981;
}

QLabel#QueueStatusIcon[state="file_status_failed"],
QLabel#QueueStatusIcon[state="file_status_model_failed"],
QLabel#QueueStatusIcon[state="file_status_translation_failed"] {
    background-color: #EF4444;
}

QLabel#QueueStatusIcon[state="file_status_cancelled"] {
    background-color: #F59E0B;
}

QLabel#QueueStatusText,
QLabel#QueueStatusPercent {
    color: #0F172A;
}

QLabel#QueueStatusText {
    font-weight: 500;
}

QLabel#QueueStatusPercent {
    font-weight: 600;
}

QProgressBar#QueueStatusProgress {
    min-height: 8px;
    max-height: 8px;
    border: none;
    border-radius: 4px;
    background-color: #E1E6EF;
}

QProgressBar#QueueStatusProgress::chunk {
    border-radius: 4px;
    background-color: #2563EB;
}

QHeaderView::section {
    min-height: 44px;
    padding-left: 10px;
    padding-right: 10px;
    background-color: #FFFFFF;
    color: #334155;
    font-weight: 600;
    border: none;
    border-bottom: 1px solid #E5EAF2;
}

QHeaderView::section:first {
    border-top-left-radius: 11px;
}

QHeaderView::section:last {
    border-top-right-radius: 11px;
}

QProgressBar {
    min-height: 10px;
    max-height: 10px;
    border: none;
    border-radius: 5px;
    background-color: #E1E6EF;
    text-align: center;
    color: transparent;
}

QProgressBar::chunk {
    border-radius: 5px;
    background-color: #2563EB;
}

QPlainTextEdit {
    background-color: #F9FAFB;
    border: 1px solid #D8DEE8;
    border-radius: 10px;
    padding: 10px;
    color: #334155;
    font-family: "Consolas", "Microsoft YaHei", monospace;
}

QCheckBox {
    color: #334155;
    spacing: 8px;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 6px;
    border: 1px solid #CBD5E1;
    background-color: #FFFFFF;
}

QCheckBox::indicator:checked {
    image: url("__CHECK_WHITE_ICON__");
    background-color: #2563EB;
    border-color: #2563EB;
}

QCheckBox::indicator:disabled {
    background-color: #F3F6FB;
    border-color: #E5E7EB;
}

QLabel#StatusIcon {
    color: #35C759;
    border: 2px solid #35C759;
    border-radius: 18px;
    font-size: 16pt;
    font-weight: 700;
    background-color: #FFFFFF;
}

QLabel#StatusIcon[state="processing"] {
    color: #2563EB;
    border-color: #2563EB;
}

QLabel#StatusIcon[state="warning"] {
    color: #F59E0B;
    border-color: #F59E0B;
}

QLabel#StatusIcon[state="danger"] {
    color: #EF4444;
    border-color: #EF4444;
}

QLabel#StatusPercent {
    color: #334155;
    font-weight: 600;
}

#EmptyState {
    background-color: #FFFFFF;
    border: 1px dashed #93C5FD;
    border-radius: 14px;
}

QMenu {
    background-color: #FFFFFF;
    border: 1px solid #D8DEE8;
    border-radius: 12px;
    padding: 8px;
}

QMenu::item {
    min-height: 40px;
    padding: 8px 36px 8px 34px;
    border-radius: 8px;
    border: 1px solid transparent;
    color: #0F172A;
}

QMenu::item:selected {
    background-color: #F3F7FF;
    border-color: #D8E4FF;
    color: #0F172A;
}

QMenu::icon {
    padding-left: 10px;
}

QMenu::item:disabled {
    color: #94A3B8;
}

QMenu::separator {
    height: 1px;
    background-color: #E5EAF2;
    margin: 6px 8px;
}

QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    border: 1px solid #D8DEE8;
    border-radius: 10px;
    padding: 6px;
    selection-background-color: #EEF4FF;
    selection-color: #0F172A;
    outline: none;
}

QComboBox QAbstractItemView::item {
    min-height: 34px;
    padding: 6px 10px;
    border-radius: 8px;
}

QDialog,
QMessageBox {
    background-color: #F8FAFC;
}

QMessageBox QLabel {
    color: #0F172A;
    background: transparent;
}

QMessageBox QPushButton {
    min-width: 104px;
}

QToolTip {
    color: #0F172A;
    background-color: #FFFFFF;
    border: 1px solid #D8DEE8;
    border-radius: 8px;
    padding: 6px 8px;
}

QScrollBar:vertical {
    background: transparent;
    width: 10px;
    margin: 4px 2px 4px 0;
}

QScrollBar::handle:vertical {
    background: #CBD5E1;
    border-radius: 5px;
    min-height: 28px;
}

QScrollBar::handle:vertical:hover {
    background: #94A3B8;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0;
}
""".replace("__CHEVRON_DOWN_ICON__", CHEVRON_DOWN_ICON_PATH.as_posix()).replace(
    "__CHECK_WHITE_ICON__", CHECK_WHITE_ICON_PATH.as_posix()
)
