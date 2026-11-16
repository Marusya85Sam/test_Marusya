from homework_04.base import MediaFile


class AudioFile(MediaFile):
    def __init__(self, name, size, created_at, owner, storage, duration, bitrate, artist):
        super().__init__(name, size, created_at, owner, storage)
        # Свои метаданные для аудио
        self.duration = duration
        self.bitrate = bitrate
        self.artist = artist

    def convert(self, new_format):
        # Перекодирование аудио (например, в mp3 )
        pass

    def extract_features(self):
        # Извлечение аудиодорожки
        pass