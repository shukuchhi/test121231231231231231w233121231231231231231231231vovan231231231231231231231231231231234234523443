"""
Collect 9 — выбор режима, прохождение туториала (если есть), старт игры.
"""

import sys, os, time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.adb_helper import check_adb_devices
from utils.adb_utils import connect_adb, take_screenshot, tap
from utils.image_processing import find_template


def run(serial=None):
    print("Starting Collect 9...")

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
    vibor_obich = os.path.join(base_dir, "templates", "vibor_obich.png")
    tutorial_t = os.path.join(base_dir, "templates", "tutorial.png")
    ok_tutor_t = os.path.join(base_dir, "templates", "ok_tutor.png")

    max_attempts = 60

    # 1. Клик выбора режима
    mode_select = (1348, 983)
    print(f"Tapping mode select at {mode_select}")
    tap(device, mode_select[0], mode_select[1])

    # 2. Ищем vibor_obich.png (60 попыток)
    attempt = 0
    while attempt < max_attempts:
        sp = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for 'vibor_obich' interface...")
        if find_template(sp, vibor_obich):
            print("'vibor_obich' interface detected!")
            break
        print("'vibor_obich' interface not detected yet")
        time.sleep(1)
        attempt += 1

    time.sleep(2)

    # 3. Тык на обычный режим
    obichny = (1722, 513)
    print(f"Tapping normal mode at {obichny}")
    tap(device, obichny[0], obichny[1])

    time.sleep(4)

    # 4. Ищем tutorial.png — если есть, проходим тутор
    tutorial_found = False
    attempt = 0
    while attempt < 10:
        sp = take_screenshot(device)
        print(f"Attempt {attempt + 1}: Checking for 'tutorial' interface...")
        if find_template(sp, tutorial_t):
            print("Tutorial detected! Starting tutorial clicks...")
            tutorial_found = True
            break
        print("Tutorial not detected yet")
        time.sleep(1)
        attempt += 1

    if tutorial_found:
        # Клики тутора: (1835, 554) × 4 с паузой 1 сек
        tutor_click = (1835, 554)
        for i in range(4):
            print(f"Tutorial click {i + 1}/4 at {tutor_click}")
            tap(device, tutor_click[0], tutor_click[1])
            time.sleep(1)

        # Ищем ok_tutor.png
        attempt = 0
        while attempt < max_attempts:
            sp = take_screenshot(device)
            print(f"Attempt {attempt + 1}: Checking for 'ok_tutor' button...")
            if find_template(sp, ok_tutor_t):
                print("'ok_tutor' detected! Confirming tutorial...")
                break
            print("'ok_tutor' not detected yet")
            time.sleep(1)
            attempt += 1
        else:
            print("'ok_tutor' not found, continuing anyway...")

        ok_tutor_click = (964, 964)
        print(f"Tapping ok_tutor at {ok_tutor_click}")
        tap(device, ok_tutor_click[0], ok_tutor_click[1])
    else:
        print("Tutorial not present, skipping...")

    # 5. Мы в лобби — ждём 3 сек и стартуем игру
    time.sleep(3)

    start_game = (659, 901)
    print(f"Tapping start game at {start_game}")
    tap(device, start_game[0], start_game[1])

    print("Collect 9 completed.")


if __name__ == "__main__":
    run()
