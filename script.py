import keyboard
import subprocess
import platform
import os
from datetime import datetime
from playsound3 import playsound
import logging
import sys

logging.basicConfig(
    format='%(asctime)s - %(levelname)s - %(message)s',
    level=logging.DEBUG,
    handlers=[
        logging.FileHandler("music.log", mode="a"),
        logging.StreamHandler(sys.stdout)
    ],
    force=True
)

logger = logging.getLogger("music-logger")


def clear_console():
    system_name = platform.system()
    if system_name == "Windows":
        subprocess.run("cls", shell=True)
    else:
        subprocess.run("clear", shell=True)

class Colors:
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    RESET = '\033[0m'

class Music:
    __slots__ = ("name", "path", "is_exit")

    def __init__(self, name:str, path:str, is_exit:bool=False):
        self.name = name
        self.path = path
        self.is_exit = is_exit


class User:
    def __init__(self, name:str):
        self.name = name

    def logged(self, text:str):
        logger.info(f"User {self.name} is {text}.")

        for handler in logging.getLogger().handlers:
            handler.flush = handler.stream.flush

user = User("Murad")
print(user.name)
user.logged("logged")

menu = ["1.Exit", "2.Select Music", "3.Most Listed Music"]

selector_main = 0

directory_path="music"

def most_played_music():
    while True:
        clear_console()
        logger_music = []
        with open("music.log", "r") as f:
            for line in f:
                line = line.strip()
                if line.split(' - ')[1] == "WARNING":
                    name_full = ""
                    if len(line.split(' - ')[2:]) > 1:
                        for item in line.split(' - ')[2:]:
                            name_full = name_full + " - " + item.lstrip(" ")
                    else:
                        name_full = line.split(' - ')[2].lstrip(" ")

                    logger_music.append(name_full)

        say = []

        for a in set(logger_music):
            count = logger_music.count(a)
            say.append(count)

        maximum = max(say)

        id = say.index(maximum)

        print(list(set(logger_music))[id])

        key = keyboard.read_event()

        if key.event_type == keyboard.KEY_DOWN:
            break




def play_music(music:Music):
    print("Playing " + music.name)
    start_time = datetime.now()

    sound_obj = playsound(music.path, block=False)

    print("Press 'E' to stop early...")

    while sound_obj.is_alive():
        if keyboard.is_pressed("e"):
            sound_obj.stop()
            print("Stopped playback early!")
            break

    end_time = datetime.now()
    logger.warning(f"Played {str(music.name)}")
    # for handler in logging.getLogger().handlers:
    #     handler.flush = handler.stream.flush

def file_selector():
    selector_music = 0

    contents = os.listdir(directory_path)

    music_list = []

    for content in contents:
        music = Music(content[0:len(content)-4], f"{directory_path}\\{content}")
        music_list.append(music)

    music_list.append(Music("Exit", "", True))

    while True:

        clear_console()

        for sound in range(len(music_list)):
            if sound == selector_music:
                print(Colors.GREEN + music_list[sound].name + Colors.RESET)

            else:
                print(music_list[sound].name)

        key = keyboard.read_event()

        if key.event_type == keyboard.KEY_DOWN:

            if key.name == "down":
                if selector_music == len(music_list) - 1:
                    selector_music = 0
                else:
                    selector_music += 1

            elif key.name == "up":
                if selector_music == 0:
                    selector_music = len(music_list) - 1
                else:
                    selector_music -= 1

            elif key.name == "enter":
                if music_list[selector_music].is_exit:
                    break
                else:
                    play_music(music_list[selector_music])

            else:
                pass

        else:
            pass

while True:

    clear_console()

    for s in range(len(menu)):
        if s == selector_main:
            print(Colors.GREEN + menu[s] + Colors.RESET)

        else:
            print(menu[s])

    event = keyboard.read_event()

    if event.event_type == keyboard.KEY_DOWN:

        if event.name == "down":
            if selector_main == len(menu) - 1:
                selector_main = 0
            else:
                selector_main += 1

        elif event.name == "up":
            if selector_main == 0:
                selector_main = len(menu) - 1
            else:
                selector_main -= 1

        elif event.name == "enter":
            if selector_main == 0:
                user.logged("logout")
                break

            elif selector_main == 1:
                file_selector()

            else:
                most_played_music()

        else:
            pass

    else:
        pass