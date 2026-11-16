class MediaFile:
    """Общий класс для всех медиафайлов."""

    def __init__(self, name, size, created_at, owner, storage):
        self.name = name
        self.size = size
        self.created_at = created_at
        self.owner = owner
        self.storage = storage

    def save(self):
        # Сохраняет файл в выбранное удаленное хранилище
        self.storage.save(self.name)

    def update(self, new_name=None, new_owner=None):
        # Обновляет имя или владельца файла
        if new_name:
            self.storage.update(self.name, new_name)
            self.name = new_name
        if new_owner:
            self.owner = new_owner

    def delete(self):
        # Удаляет файл из удаленного хранилища
        self.storage.delete(self.name)

    def convert(self, new_format):
        # Конвертирует файл в другой формат (у аудио, видео и фото своя логика)
        pass

    def extract_features(self):
        # Извлекает признаки из файла (у аудио, видео и фото своя логика)
        pass