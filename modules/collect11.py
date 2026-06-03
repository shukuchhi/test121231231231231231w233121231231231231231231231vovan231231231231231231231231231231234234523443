"""
Collect 11 — сбор наград с этапом прироста (prirost → shoprosta).
"""

import sys, os, time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.adb_helper import check_adb_devices
from utils.adb_utils import connect_adb, take_screenshot, tap
from utils.image_processing import find_template


def run(serial=None):
    print("Starting Collect 11...")

    if not check_adb_devices():
        print("Exiting due to ADB connection issues.")
        return

    print("Attempting to connect to device...")
    try:
        device = connect_adb(serial)
        print("Device connected successfully!")
    except Exception as e:
        print(f"Error connecting to device: {e}")
        return

    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    interfaceprod_template = os.path.join(base_dir, "templates", "interfaceprod.png")
    interface_template = os.path.join(base_dir, "templates", "match_podtv.png")
    interface1_template = os.path.join(base_dir, "templates", "collect3_2.png")
    interface2_template = os.path.join(base_dir, "templates", "pyat.png")
    interfaceprod_template = os.path.join(base_dir, "templates", "proda8lvl.png")
    prirost_t = os.path.join(base_dir, "templates", "prirost.png")
    shoprosta_t = os.path.join(base_dir, "templates", "shoprosta.png")

    time.sleep(2)

    # 1. Нажимаем по координате
    first_coords = (877, 1000)
    print(f"Tapping first button at {first_coords}")
    tap(device, first_coords[0], first_coords[1])
    time.sleep(0.25)
    tap(device, first_coords[0], first_coords[1])
    time.sleep(0.55)
    tap(device, first_coords[0], first_coords[1])

    max_attempts = 30  # Максимальное количество попыток для поиска интерфейса
    attempt = 0
    while attempt < max_attempts:
        screenshot_path = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for first interface...")
        if find_template(screenshot_path, interfaceprod_template):
            print("First interface detected!")
            break
        print("First interface not detected yet")
        time.sleep(1)
        attempt += 1

    proda = (1743, 1017)
    tap(device,  proda[0], proda[1])
    time.sleep(1)
    tap(device,  proda[0], proda[1])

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
    time.sleep(4)

    # 4. Ждём pyat.png
    attempt = 0
    while attempt < max_attempts:
        sp = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for pyat interface...")
        if find_template(sp, interface2_template):
            print("Pyat detected!")
            break
        print("Pyat not detected yet")
        time.sleep(1)
        attempt += 1
    else:
        raise Exception("Pyat interface not detected in time.")

    time.sleep(10)

    prirost777=(146, 203)
    tap(device, prirost777[0], prirost777[1])
    time.sleep(0.25)
    tap(device, prirost777[0], prirost777[1])

    # === ЭТАП ПРИРОСТА ===
    # Ждём 5 сек — загрузка ивентов
    print("Waiting for 5 seconds (event loading)...")
    time.sleep(5)

    # Ищем prirost.png
    attempt = 0
    while attempt < max_attempts:
        sp = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for prirost interface...")
        if find_template(sp, prirost_t):
            print("Prirost detected!")
            break
        print("Prirost not detected yet")
        time.sleep(1)
        attempt += 1
    else:
        raise Exception("Prirost interface not detected in time.")

    # (312, 756)
    prirost_click = (312, 756)
    print(f"Tapping prirost button at {prirost_click}")
    tap(device, prirost_click[0], prirost_click[1])

    time.sleep(5)

    # (939, 990)
    prirost_next = (939, 990)
    print(f"Tapping prirost next at {prirost_next}")
    tap(device, prirost_next[0], prirost_next[1])

    # Ищем shoprosta.png
    attempt = 0
    while attempt < max_attempts:
        sp = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for shoprosta interface...")
        if find_template(sp, shoprosta_t):
            print("Shoprosta detected!")
            break
        print("Shoprosta not detected yet")
        time.sleep(1)
        attempt += 1
    else:
        raise Exception("Shoprosta interface not detected in time.")

    time.sleep(3)

    # (1852, 206)
    shoprosta_click = (1852, 206)
    print(f"Tapping shoprosta button at {shoprosta_click}")
    tap(device, shoprosta_click[0], shoprosta_click[1])

    time.sleep(5)

    # (968, 1024)
    shoprosta_confirm = (968, 1024)
    print(f"Tapping shoprosta confirm at {shoprosta_confirm}")
    tap(device, shoprosta_confirm[0], shoprosta_confirm[1])

    time.sleep(3)

    # Выход × 2
    exit_coords = (150, 50)
    print(f"Tapping exit button at {exit_coords}")
    tap(device, exit_coords[0], exit_coords[1])

    time.sleep(2)

    print(f"Tapping exit button at {exit_coords}")
    tap(device, exit_coords[0], exit_coords[1])

    print("Collect 11 completed.")


if __name__ == "__main__":
    run()
