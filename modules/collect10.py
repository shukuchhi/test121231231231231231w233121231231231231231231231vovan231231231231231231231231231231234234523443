"""
Collect 10 — сбор наград с дополнительным этапом эмблем (emblems → poluchit).
"""

import sys, os, time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.adb_helper import check_adb_devices
from utils.adb_utils import connect_adb, take_screenshot, tap
from utils.image_processing import find_template


def run(serial=None):
    print("Starting Collect 10...")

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
    emblems_t = os.path.join(base_dir, "templates", "emblems.png")
    poluchit_t = os.path.join(base_dir, "templates", "poluchit.png")

    max_attempts = 30

    time.sleep(2)

    # 1. Нажимаем по координате
    first_coords = (877, 1000)
    print(f"Tapping first button at {first_coords}")
    tap(device, first_coords[0], first_coords[1])
    time.sleep(0.25)
    tap(device, first_coords[0], first_coords[1])
    time.sleep(0.55)
    tap(device, first_coords[0], first_coords[1])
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

    time.sleep(3)
    time.sleep(2)

    # === ДОПОЛНИТЕЛЬНЫЙ ЭТАП: ЭМБЛЕМЫ ===
    # Тапаем (485, 1014)
    emblems_enter = (485, 1014)
    print(f"Tapping emblems enter at {emblems_enter}")
    tap(device, emblems_enter[0], emblems_enter[1])

    # Ищем emblems.png
    emblems_found = False
    attempt = 0
    while attempt < max_attempts:
        sp = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for emblems interface...")
        if find_template(sp, emblems_t):
            print("Emblems detected!")
            emblems_found = True
            break
        print("Emblems not detected yet")
        time.sleep(1)
        attempt += 1

    if emblems_found:
        time.sleep(3)

        # Тапаем (133, 284)
        emblems_item = (133, 284)
        print(f"Tapping emblems item at {emblems_item}")
        tap(device, emblems_item[0], emblems_item[1])

        # Ищем poluchit.png
        attempt = 0
        while attempt < max_attempts:
            sp = take_screenshot(device)
            print(f"Attempt {attempt + 1}: Checking for poluchit button...")
            if find_template(sp, poluchit_t):
                print("Poluchit detected!")
                break
            print("Poluchit not detected yet")
            time.sleep(1)
            attempt += 1
        else:
            print("Poluchit not found, continuing...")

        time.sleep(3)

        # (961, 787)
        poluchit_confirm = (961, 787)
        print(f"Tapping poluchit confirm at {poluchit_confirm}")
        tap(device, poluchit_confirm[0], poluchit_confirm[1])

        time.sleep(5)

        # (172, 54) — выход из эмблем
        emblems_exit = (172, 54)
        print(f"Tapping emblems exit at {emblems_exit}")
        tap(device, emblems_exit[0], emblems_exit[1])

    # === ДАЛЬШЕ КАК ОБЫЧНО: снова ищем pyat.png ===
    attempt = 0
    while attempt < max_attempts:
        sp = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for pyat interface (2)...")
        if find_template(sp, interface2_template):
            print("Pyat detected (2)!")
            break
        print("Pyat not detected yet (2)")
        time.sleep(1)
        attempt += 1
    else:
        raise Exception("Pyat interface not detected in time (2).")

    time.sleep(3)
    print("Waiting for 2 seconds...")
    time.sleep(2)

    # (1887, 1011) × 3
    thirteenth_coords = (1887, 1011)
    print(f"Tapping thirteenth button at {thirteenth_coords}")
    tap(device, thirteenth_coords[0], thirteenth_coords[1])

    print("Waiting for 3 seconds...")
    time.sleep(3)
    tap(device, thirteenth_coords[0], thirteenth_coords[1])

    time.sleep(3)
    tap(device, thirteenth_coords[0], thirteenth_coords[1])

    # (670, 890)
    fourteenth_coords = (670, 890)
    print(f"Tapping fourteenth button at {fourteenth_coords}")
    tap(device, fourteenth_coords[0], fourteenth_coords[1])

    print("Collect 10 completed.")


if __name__ == "__main__":
    run()
