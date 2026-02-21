from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QObject, Signal, QUrl

class AudioEngine(QObject):
    positionChanged = Signal(int)
    durationChanged = Signal(int)
    stateChanged = Signal(QMediaPlayer.PlaybackState)
    mediaStatusChanged = Signal(QMediaPlayer.MediaStatus)
    playbackFinished = Signal()

    def __init__(self):
        super().__init__()
        self.player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.player.setAudioOutput(self.audio_output)
        
        # Connect internal signals to external signals
        self.player.positionChanged.connect(self.positionChanged.emit)
        self.player.durationChanged.connect(self.durationChanged.emit)
        self.player.playbackStateChanged.connect(self.stateChanged.emit)
        self.player.mediaStatusChanged.connect(self._handle_media_status)

    def load_file(self, file_path):
        if not file_path:
            return
        self.player.setSource(QUrl.fromLocalFile(file_path))

    def play(self):
        self.player.play()

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop()

    def set_position(self, ms):
        if self.player.isSeekable():
            self.player.setPosition(ms)
        else:
            # If not seekable yet, QMediaPlayer might ignore it
            # We handle this in MainWindow by waiting for LoadedMedia
            pass

    def set_volume(self, volume_percent):
        self.audio_output.setVolume(volume_percent / 100.0)

    def _handle_media_status(self, status):
        self.mediaStatusChanged.emit(status)
        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            self.playbackFinished.emit()
            
    def get_duration(self):
        return self.player.duration()
    
    def get_position(self):
        return self.player.position()
