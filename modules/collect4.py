import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import time
import subprocess
from utils.adb_utils import connect_adb, take_screenshot, tap
from utils.image_processing import find_template

def check_adb_devices():
    """Проверяем, есть ли подключенные устройства через ADB."""
    try:
        result = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
        print("ADB devices output:")
        print(result.stdout)
        if "device" not in result.stdout:
            print("No devices found via ADB. Please ensure your emulator is running and connected.")
            return False
        return True
    except Exception as e:
        print(f"Error checking ADB devices: {e}")
        return False

def run(serial=None):
    print("Starting Game 1 AFK bot...")

    # Проверяем ADB перед подключением
    if not check_adb_devices():
        print("Exiting due to ADB connection issues.")
        return

    # Подключение к устройству
    print("Attempting to connect to device...")
    try:
        device = connect_adb(serial)
        print("Device connected successfully!")
    except Exception as e:
        print(f"Error connecting to device: {e}")
        return

    # Определяем абсолютный путь к шаблонам
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    interface_template = os.path.join(base_dir, "templates", "match_podtv.png")
    interface1_template = os.path.join(base_dir, "templates", "collect3_2.png")  # Первый интерфейс
    interface2_template = os.path.join(base_dir, "templates", "pyat.png")
    interface3_template = os.path.join(base_dir, "templates", "collect2.png")
    print(f"Looking for first interface at: {interface1_template}")
    print(f"Looking for second interface at: {interface2_template}")

    # 1. Нажимаем на координаты
    first_coords = (877, 1000)  # Замени на свои координаты
    print(f"Tapping first button at {first_coords}")
    tap(device, first_coords[0], first_coords[1])
    time.sleep(0.25)
    tap(device, first_coords[0], first_coords[1])
    time.sleep(0.75)
    tap(device, first_coords[0], first_coords[1])
    time.sleep(1)
    tap(device, first_coords[0], first_coords[1])
               
     # 2. Ждем первый интерфейс и нажимаем кнопку
    max_attempts = 30  # Максимальное количество попыток для поиска интерфейса
    attempt = 0
    while attempt < max_attempts:
        screenshot_path = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for first interface...")
        if find_template(screenshot_path, interface_template):
            print("First interface detected!")
            break
        print("First interface not detected yet")
        time.sleep(1)
        attempt += 1
    else:
        raise Exception("First interface not detected in time.")
    
    time.sleep(1)

    # Нажимаем кнопку на первом интерфейсе
    second_coords = (1750, 990)
    print(f"Tapping second button at {second_coords}")
    tap(device, second_coords[0], second_coords[1])
    time.sleep(0.25)
    tap(device, second_coords[0], second_coords[1])
    time.sleep(0.25)

    # 3. По скриншоту collect3_1.png нажимаем на кнопку
    max_attempts = 30  # Максимальное количество попыток для поиска интерфейса
    attempt = 0
    while attempt < max_attempts:
        screenshot_path = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for first interface...")
        if find_template(screenshot_path, interface1_template):
            print("First interface detected!")
            break
        print("First interface not detected yet")
        time.sleep(1)
        attempt += 1
    else:
        raise Exception("First interface not detected in time.")
    time.sleep(1)
    opros = (1616, 170)
    tap(device, opros[0], opros[1])
    time.sleep(0.5)
    third_coords = (1737, 1039)  # Замени на свои координаты
    print(f"Tapping third button at {third_coords}")
    tap(device, third_coords[0], third_coords[1])
    time.sleep(0.25)
    tap(device, third_coords[0], third_coords[1])
    time.sleep(2)
    tap(device, opros[0], opros[1])
    time.sleep(0.25)
    tap(device, opros[0], opros[1])
    time.sleep(0.25)
    tap(device, third_coords[0], third_coords[1])
    time.sleep(0.25)
    tap(device, third_coords[0], third_coords[1])

    time.sleep(6)

    exit = (150, 50)
    print(f"Tapping exit button at {exit}")
    tap(device, exit[0], exit[1])

    time.sleep(2)

    # 5. По скриншоту collect4_2.png нажимаем на кнопку
    attempt = 0
    while attempt < max_attempts:
        screenshot_path = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for second interface...")
        if find_template(screenshot_path, interface3_template):
            print("Second interface detected!")
            break
        print("Second interface not detected yet")
        time.sleep(1)
        attempt += 1
    else:
        raise Exception("Second interface not detected in time.")
    
    time.sleep(5)

    fourth_coords = (101, 1018)  # Замени на свои координаты
    print(f"Tapping fourth button at {fourth_coords}")
    tap(device, fourth_coords[0], fourth_coords[1])

    # 6. Ждем 2 секунды
    print("Waiting for 2 seconds...")
    time.sleep(8)

    # 7. Нажимаем на кнопку
    fifth_coords = (882, 730)  # Замени на свои координаты
    print(f"Tapping fifth button at {fifth_coords}")
    tap(device, fifth_coords[0], fifth_coords[1])

    # 8. Через 1 секунду
    print("Waiting for 1 second...")
    time.sleep(3)

    # 9. Нажимаем на кнопку
    sixth_coords = (1490, 888)  # Замени на свои координаты
    print(f"Tapping sixth button at {sixth_coords}")
    tap(device, sixth_coords[0], sixth_coords[1])

    time.sleep(3)

    ispolzovat = (950, 960)
    print(f"Tapping sixth button at {ispolzovat}")
    tap(device, ispolzovat[0], ispolzovat[1])

    time.sleep(4)

    podtverdit = (1649, 935)
    print(f"Tapping sixth button at {podtverdit}")
    tap(device, podtverdit[0], podtverdit[1])
    
    time.sleep(3)

    strelka = (100,50)
    print(f"Tapping sixth button at {strelka}")
    tap(device, strelka[0], strelka[1])


    time.sleep(4)

    # 4. По скриншоту collect3_2.png нажимаем на кнопку
    attempt = 0
    while attempt < max_attempts:
        screenshot_path = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for second interface...")
        if find_template(screenshot_path, interface2_template):
            print("Second interface detected!")
            break
        print("Second interface not detected yet")
        time.sleep(1)
        attempt += 1
    else:
        raise Exception("Second interface not detected in time.")
    
    time.sleep(3)
    print("Waiting for 1 second...")
    time.sleep(2)

    # 17. Нажимаем на координаты
    thirteenth_coords = (1887, 1011)  # Замени на свои координаты
    print(f"Tapping thirteenth button at {thirteenth_coords}")
    tap(device, thirteenth_coords[0], thirteenth_coords[1])

    # 18. Ждем 3 секунды
    print("Waiting for 3 seconds...")
    time.sleep(3)

    # 19. Нажимаем на координаты
    fourteenth_coords = (670, 890)  # Замени на свои координаты
    print(f"Tapping fourteenth button at {fourteenth_coords}")
    tap(device, fourteenth_coords[0], fourteenth_coords[1])

    print("Reward collection for Game 4 completed.")

if __name__ == "__main__":
    run()