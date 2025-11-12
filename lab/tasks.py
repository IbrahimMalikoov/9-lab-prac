
class AudioSystem:
    """Подсистема для управления звуком."""
    def turn_on(self):
        print("Аудиосистема включена.")

    def set_volume(self, level: int):
        print(f"Громкость аудио установлена на {level}.")

    def turn_off(self):
        print("Аудиосистема выключена.")

class VideoProjector:
    """Подсистема для управления видео."""
    def turn_on(self):
        print("Видеопроектор включен.")

    def set_resolution(self, resolution: str):
        print(f"Разрешение видео установлено на {resolution}.")

    def turn_off(self):
        print("Видеопроектор выключен.")

class LightingSystem:
    """Подсистема для управления освещением."""
    def turn_on(self):
        print("Освещение включено.")

    def set_brightness(self, level: int):
        print(f"Яркость освещения установлена на {level}.")

    def turn_off(self):
        print("Освещение выключено.")



class HomeTheaterFacade:
    """
    Фасад, который предоставляет упрощённый интерфейс для управления
    всеми подсистемами домашнего кинотеатра.
    """
    def __init__(self, audio: AudioSystem, video: VideoProjector, lights: LightingSystem):
        # Сохраняем ссылки на объекты подсистем
        self._audio_system = audio
        self._video_projector = video
        self._lighting_system = lights

    def start_movie(self):
        """Один простой метод для сложной последовательности действий."""
        print("\nПодготовка к просмотру фильма...")
        self._lighting_system.turn_on()
        self._lighting_system.set_brightness(5) # Приглушаем свет
        self._audio_system.turn_on()
        self._audio_system.set_volume(8)
        self._video_projector.turn_on()
        self._video_projector.set_resolution("1080p Full HD")
        print("Фильм начался. Приятного просмотра!")

    def end_movie(self):
        """Один простой метод для завершения просмотра."""
        print("\nЗавершение просмотра фильма...")
        self._video_projector.turn_off()
        self._audio_system.turn_off()
        self._lighting_system.turn_off() # Можно было бы включить свет на полную
        print("Кинотеатр выключен.")


audio = AudioSystem()
video = VideoProjector()
lights = LightingSystem()

home_theater = HomeTheaterFacade(audio, video, lights)
home_theater.start_movie()
home_theater.end_movie()


# 2 Тапсырма -----------------------------------


print("\n\n--- Демонстрация паттерна Компоновщик ---")

from abc import ABC, abstractmethod
from typing import List

class FileSystemComponent(ABC):
    """
    Абстрактный класс, который определяет общий интерфейс для
    простых (File) и составных (Directory) объектов.
    """
    def __init__(self, name: str):
        self._name = name

    @abstractmethod
    def display(self, depth: int):
        """Абстрактный метод для отображения компонента."""
        pass

    def add(self, component: 'FileSystemComponent'):
        raise NotImplementedError("Этот компонент не может содержать другие.")

    def remove(self, component: 'FileSystemComponent'):
        raise NotImplementedError("Этот компонент не может содержать другие.")



class File(FileSystemComponent):
    """Класс-лист, представляющий файл."""
    def __init__(self, name: str):
        super().__init__(name)

    def display(self, depth: int):
        # Отображаем файл с отступом
        print(f"{'-' * depth} Файл: {self._name}")



class Directory(FileSystemComponent):
    """Класс-контейнер, который может содержать другие компоненты."""
    def __init__(self, name: str):
        super().__init__(name)
        self._children: List[FileSystemComponent] = []

    def add(self, component: FileSystemComponent):
        """Добавляет дочерний компонент."""
        self._children.append(component)

    def remove(self, component: FileSystemComponent):
        """Удаляет дочерний компонент."""
        self._children.remove(component)

    def display(self, depth: int):
        print(f"{'-' * depth}+ Директория: {self._name}")
        for component in self._children:
            component.display(depth + 2)


root = Directory("Корневая папка")
file1 = File("readme.txt")
file2 = File("image.jpg")

sub_dir = Directory("Документы")
sub_file1 = File("отчет.docx")
sub_file2 = File("презентация.pptx")

sub_sub_dir = Directory("Архив")
archive_file = File("старый_проект.zip")

root.add(file1)
root.add(file2)
root.add(sub_dir)

sub_dir.add(sub_file1)
sub_dir.add(sub_file2)
sub_dir.add(sub_sub_dir)

sub_sub_dir.add(archive_file)
print("\nОтображение структуры файловой системы:")
root.display(1)