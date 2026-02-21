import os
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                               QPushButton, QSlider, QLabel, QFileDialog, QListWidget)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtMultimedia import QMediaPlayer

from audio_engine import AudioEngine
from state_manager import StateManager
from styles import STYLE_SHEET

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Audiolibros Pro")
        self.resize(500, 700)
        
        self.audio = AudioEngine()
        self.state = StateManager()
        self.pending_position = 0
        
        self._init_ui()
        self._setup_connections()
        self._load_initial_state()
        
        # Timer to periodically save state (every 30 seconds while playing)
        self.save_timer = QTimer(self)
        self.save_timer.timeout.connect(self._auto_save)
        self.save_timer.start(30000)

    def _init_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("mainContainer")
        self.setCentralWidget(central_widget)
        self.setStyleSheet(STYLE_SHEET)
        
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(30, 40, 30, 40)
        layout.setSpacing(20)
        
        # Header
        self.title_label = QLabel("Seleccione un audiolibro")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setWordWrap(True)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.title_label)
        
        # Progress Bar
        self.progress_slider = QSlider(Qt.Orientation.Horizontal)
        layout.addWidget(self.progress_slider)
        
        time_layout = QHBoxLayout()
        self.current_time_label = QLabel("00:00:00")
        self.current_time_label.setObjectName("timeLabel")
        self.total_time_label = QLabel("00:00:00")
        self.total_time_label.setObjectName("timeLabel")
        time_layout.addWidget(self.current_time_label)
        time_layout.addStretch()
        time_layout.addWidget(self.total_time_label)
        layout.addLayout(time_layout)
        
        # Controls
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(15)
        
        self.open_button = QPushButton("Abrir")
        
        self.play_button = QPushButton("Play")
        self.play_button.setObjectName("playButton")
        self.play_button.setMinimumWidth(100)
        
        self.stop_button = QPushButton("Stop")
        
        controls_layout.addStretch()
        controls_layout.addWidget(self.open_button)
        controls_layout.addWidget(self.play_button)
        controls_layout.addWidget(self.stop_button)
        controls_layout.addStretch()
        layout.addLayout(controls_layout)
        
        # Volume
        volume_layout = QHBoxLayout()
        volume_layout.addWidget(QLabel("Vol"))
        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(self.state.get_volume())
        self.audio.set_volume(self.state.get_volume())
        volume_layout.addWidget(self.volume_slider)
        layout.addLayout(volume_layout)
        
        # History
        layout.addWidget(QLabel("Historial Reciente:"))
        self.history_list = QListWidget()
        self.history_list.setObjectName("historyList")
        self.history_list.addItems([os.path.basename(f) for f in self.state.state["history"]])
        layout.addWidget(self.history_list)

    def _setup_connections(self):
        self.open_button.clicked.connect(self._open_file)
        self.play_button.clicked.connect(self._toggle_playback)
        self.stop_button.clicked.connect(self.audio.stop)
        
        self.progress_slider.sliderMoved.connect(self.audio.set_position)
        self.volume_slider.valueChanged.connect(self.audio.set_volume)
        
        self.audio.positionChanged.connect(self._update_position)
        self.audio.durationChanged.connect(self._update_duration)
        self.audio.stateChanged.connect(self._update_state)
        self.audio.mediaStatusChanged.connect(self._handle_media_status)
        
        self.history_list.itemDoubleClicked.connect(self._load_from_history)

    def _load_initial_state(self):
        last_file = self.state.get_last_file()
        if last_file and os.path.exists(last_file):
            self.pending_position = self.state.get_last_position()
            self._load_audio(last_file, reset_position=False)

    def _open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Abrir Audiolibro", "", "Audio Files (*.mp3 *.wav *.m4a *.aac)"
        )
        if file_path:
            self.pending_position = 0
            self._load_audio(file_path)

    def _load_audio(self, file_path, reset_position=True):
        if reset_position:
            self.pending_position = 0
            
        self.audio.load_file(file_path)
        self.title_label.setText(os.path.basename(file_path))
        self.state.save_state(file_path=file_path)
        
        # Update history list UI
        self.history_list.clear()
        self.history_list.addItems([os.path.basename(f) for f in self.state.state["history"]])

    def _load_from_history(self, item):
        filename = item.text()
        for full_path in self.state.state["history"]:
            if os.path.basename(full_path) == filename:
                self.pending_position = 0 # Default to 0 for new selection from history
                self._load_audio(full_path)
                return

    def _handle_media_status(self, status):
        # When media is loaded and ready, apply pending position
        if status == QMediaPlayer.MediaStatus.LoadedMedia:
            if self.pending_position > 0:
                print(f"Restaurando posición a: {self.pending_position}")
                self.audio.set_position(self.pending_position)
                # We keep pending_position until we're sure it's applied
                # Actually setPosition is still async, but usually OK here
            
        elif status == QMediaPlayer.MediaStatus.BufferedMedia:
            # Sometimes LoadedMedia is too early for some codecs
            if self.pending_position > 0:
                self.audio.set_position(self.pending_position)
                self.pending_position = 0 # Mark as applied

    def _toggle_playback(self):
        if self.audio.player.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self.audio.pause()
        else:
            self.audio.play()

    def _update_position(self, pos):
        if not self.progress_slider.isSliderDown():
            self.progress_slider.setValue(pos)
        self.current_time_label.setText(self._format_time(pos))
        # Clear pending position if player started moving
        if pos > 0:
            self.pending_position = 0

    def _update_duration(self, duration):
        self.progress_slider.setRange(0, duration)
        self.total_time_label.setText(self._format_time(duration))

    def _update_state(self, state):
        if state == QMediaPlayer.PlaybackState.PlayingState:
            self.play_button.setText("Pausa")
        else:
            self.play_button.setText("Play")

    def _format_time(self, ms):
        s = ms // 1000
        m, s = divmod(s, 60)
        h, m = divmod(m, 60)
        return f"{h:02d}:{m:02d}:{s:02d}"

    def _auto_save(self):
        if self.audio.player.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self._save_current_state()

    def _save_current_state(self):
        current_file = self.state.get_last_file()
        if not current_file:
            return
            
        # If we have a pending position and player hasn't moved, save the pending one
        pos = self.audio.get_position()
        if pos == 0 and self.pending_position > 0:
            pos = self.pending_position
            
        print(f"Guardando posición: {pos}")
        self.state.save_state(
            file_path=current_file,
            position=pos,
            volume=self.volume_slider.value()
        )

    def closeEvent(self, event):
        # Ensure we save before closing
        self._save_current_state()
        super().closeEvent(event)
