class BaseStorage:
    """Базовый класс для удаленных хранилищ."""

    def save(self, filename):
        # Сохраняет файл в хранилище
        pass

    def update(self, old_name, new_name):
        # Переименовывает или перезаписывает файл в хранилище
        pass

    def delete(self, filename):
        # Удаляет файл из хранилища
        pass


class S3Storage(BaseStorage):
    """S3-like хранилище """

    def __init__(self, bucket, endpoint, access_key):
        self.bucket = bucket
        self.endpoint = endpoint
        self.access_key = access_key

    def save(self, filename):
        # Загрузка файла в S3
        pass

    def update(self, old_name, new_name):
        # Обновление объекта
        pass

    def delete(self, filename):
        # Удаление объекта
        pass


class CloudStorage(BaseStorage):
    """Облако"""

    def __init__(self, provider, folder):
        self.provider = provider
        self.folder = folder

    def save(self, filename):
        # Загрузка файла в облако
        pass

    def update(self, old_name, new_name):
        # Переименование файла в облаке
        pass

    def delete(self, filename):
        # Удаление файла в корзину облака
        pass


class RemoteServerStorage(BaseStorage):
    """Удаленный сервер"""

    def __init__(self, host, path):
        self.host = host
        self.path = path

    def save(self, filename):
        # Отправка файла на сервер
        pass

    def update(self, old_name, new_name):
        # Переименование файла на сервере
        pass

    def delete(self, filename):
        # Удаление файла с сервера
        pass