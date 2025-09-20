import keyboard
import subprocess
import platform
import os
from datetime import datetime
from playsound3 import playsound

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

menyu = ["1.Exit","2.Select Music"]

selector_main = 0

directory_path="music"

def play_music(name):
    print("Playing " + name)
    start_time = datetime.now()

    sound_obj = playsound(f"music\\{name}", block=False)



    print("Press 'E' to stop early...")

    while sound_obj.is_alive():
        if keyboard.is_pressed("e"):
            sound_obj.stop()
            print("Stopped playback early!")
            break

    end_time = datetime.now()
    print(f"Finished at: {end_time}")
    print(f"Played for: {end_time - start_time}")

def file_selector():
    selector_music = 0

    contents = os.listdir(directory_path)

    contents.append("Exit")

    while True:

        clear_console()

        for s in range(len(contents)):
            if s == selector_music:
                print(Colors.GREEN + contents[s] + Colors.RESET)

            else:
                print(contents[s])

        event = keyboard.read_event()

        if event.event_type == keyboard.KEY_DOWN:

            if event.name == "down":
                if selector_music == len(contents) - 1:
                    selector_music = 0
                else:
                    selector_music += 1

            elif event.name == "up":
                if selector_music == 0:
                    selector_music = len(contents) - 1
                else:
                    selector_music -= 1

            elif event.name == "enter":
                if selector_music == len(contents) - 1:
                    break
                else:


                    play_music(contents[selector_music])

            else:
                pass

        else:


            pass

while True:

    clear_console()

    for s in range(len(menyu)):
        if s == selector_main:
            print(Colors.GREEN + menyu[s] + Colors.RESET)

        else:
            print(menyu[s])

    event = keyboard.read_event()

    if event.event_type == keyboard.KEY_DOWN:

        if event.name == "down":
            if selector_main == len(menyu) - 1:
                selector_main = 0
            else:
                selector_main += 1

        elif event.name == "up":
            if selector_main == 0:
                selector_main = len(menyu) - 1
            else:
                selector_main -= 1

        elif event.name == "enter":
            if selector_main == 0:
                break

            else:
                file_selector()

        else:
            pass

    else:
        pass