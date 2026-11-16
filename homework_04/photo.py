from homework_04.base import MediaFile


class PhotoFile(MediaFile):
    def __init__(self, name, size, created_at, owner, storage, width, height, camera):
        super().__init__(name, size, created_at, owner, storage)
        # Свои метаданные для фото
        self.width = width
        self.height = height
        self.camera = camera

    def convert(self, new_format):
        # Конвертация картинки (например, в jpg )
        pass

    def extract_features(self):
        # Получение данных о снимке (размер, основные цвета)
        pass