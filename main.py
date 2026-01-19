import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame
import time
import datetime


def set_alarm(alarm_time):
    print(f"Alarm set for- {alarm_time}")
    sound_file = "Projects/Alarm Clock/nokia_ring.mp3"
    is_running = True
    
    while is_running:
        current_time = datetime.datetime.now().time().replace(microsecond=0)
        print(current_time)
        
        if current_time == alarm_time:
            print("Wake Up! :)")

            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            
            is_running = False
        time.sleep(1)

def get_alarm_time():
    while True:
        try:
            alarm_time = input("Enter the alarm time (HH:MM:SS): ")
            valid_time = datetime.datetime.strptime(alarm_time, "%H:%M:%S")
            return valid_time.time() 
        except ValueError:
            print("Invalid format! Please use HH:MM:SS (24-hour format)")            
        except Exception:
            print("Something Went Wrong ! Please check your input")


alarm_time = get_alarm_time()
set_alarm(alarm_time)

