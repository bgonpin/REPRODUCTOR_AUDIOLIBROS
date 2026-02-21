STYLE_SHEET = """
QMainWindow {
    background-color: #09090b;
}

QWidget {
    color: #fafafa;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

#mainContainer {
    background-color: #09090b;
}

#titleLabel {
    font-size: 18px;
    font-weight: bold;
    color: #fafafa;
    margin-bottom: 20px;
}

#timeLabel {
    font-size: 12px;
    color: #a1a1aa;
}

QPushButton {
    background-color: #27272a;
    border: 1px solid #3f3f46;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: 500;
}

QPushButton:hover {
    background-color: #3f3f46;
}

QPushButton:pressed {
    background-color: #52525b;
}

#playButton {
    background-color: #fafafa;
    color: #18181b;
    border: none;
    font-weight: bold;
    padding: 10px 20px;
}

#playButton:hover {
    background-color: #e4e4e7;
}

QSlider::groove:horizontal {
    border: 1px solid #3f3f46;
    height: 4px;
    background: #27272a;
    margin: 2px 0;
    border-radius: 2px;
}

QSlider::handle:horizontal {
    background: #fafafa;
    border: 1px solid #3f3f46;
    width: 14px;
    height: 14px;
    margin: -6px 0;
    border-radius: 7px;
}

QSlider::sub-page:horizontal {
    background: #fafafa;
    border-radius: 2px;
}

#historyList {
    background-color: #18181b;
    border: 1px solid #27272a;
    border-radius: 8px;
    padding: 5px;
}

#historyList::item {
    padding: 10px;
    border-radius: 4px;
}

#historyList::item:selected {
    background-color: #27272a;
    color: #fafafa;
}
"""
