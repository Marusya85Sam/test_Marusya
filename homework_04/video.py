from homework_04.base import MediaFile


class VideoFile(MediaFile):
    def __init__(self, name, size, created_at, owner, storage, duration, resolution, fps):
        super().__init__(name, size, created_at, owner, storage)
        # Свои метаданные для видео
        self.duration = duration
        self.resolution = resolution
        self.fps = fps

    def convert(self, new_format):
        # Сжатие и конвертация видео (например, в mp4)
        pass

    def extract_features(self):
        # Нарезка ключевых кадров из видео
        pass