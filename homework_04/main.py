
"""
Ответ на вопрос: много ли кода придется дописать или переписать при добавлении
новых типов файлов и способов их хранения?

1. Старый код переписывать не придется.
Существующие классы трогать не нужно, они продолжат работать без изменений.

2. При добавлении нового типа файла :
Нужно только создать один новый класс, унаследовать его от MediaFile,
добавить свои уникальные свойства и прописать два метода: convert() и extract_features().
Общие поля  и работа с хранилищами подтянутся сами.

3. При добавлении нового хранилища :
Нужно просто создать новый класс на основе BaseStorage и написать в нём
три метода: save(), update() и delete(). Все существующие аудио, видео и фото
смогут сразу сохраняться в это новое хранилище без правки их кода.
"""


from homework_04.audio import AudioFile
from homework_04.video import VideoFile
from homework_04.photo import PhotoFile
from homework_04.storage import S3Storage, CloudStorage, RemoteServerStorage


# Создаем удаленные хранилища
s3 = S3Storage("my-bucket", "https://yandexcloud.net", "key123")
cloud = CloudStorage("Yandex", "/Media")
server = RemoteServerStorage("192.168.1.10", "/var/files")

# 1. Создание файлов
song = AudioFile("track.wav", 15000, "2026-11-16", "Иван", server, 180, 320, "Кино")
clip = VideoFile("video.mov", 500000, "2026-11-16", "Анна", s3, 60, "1920x1080", 30)
pic = PhotoFile("photo.png", 3200, "2026-11-16", "Иван", cloud, 1920, 1080, "Sony")

# 2. Сохранение в хранилища
song.save()
clip.save()
pic.save()

# 3. Обновление данных
clip.update(new_name="video_final.mov", new_owner="Редактор")
pic.width = 1280  # меняем метаданные фото

# 4. Действия над файлами (конвертация и извлечение фич)
song.convert("mp3")
clip.extract_features()

# 5. Удаление файлов
song.delete()
clip.delete()
pic.delete()