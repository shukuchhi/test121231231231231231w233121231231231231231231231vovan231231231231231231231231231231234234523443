import subprocess
import os
import time
from ppadb.client import Client
import cv2

from utils.adb_helper import adb as safe_adb, restart_adb_server, is_online

# Имя команды ADB
ADB_EXEC = "adb"


def connect_adb(serial=None):
    """Подключение к устройству через ppadb (с ADB-восстановлением)."""
    print(f"Connecting to ADB ({serial})...")

    # Убеждаемся что сервер запущен
    if serial:
        subprocess.run([ADB_EXEC, "connect", serial], capture_output=True, timeout=5)

    adb_client = Client(host='127.0.0.1', port=5037)

    for attempt in range(3):
        try:
            devices = adb_client.devices()
        except RuntimeError:
            print(f"[ADB] ppadb RuntimeError (попытка {attempt+1}/3), рестарт сервера...")
            restart_adb_server()
            time.sleep(3)
            adb_client = Client(host='127.0.0.1', port=5037)
            try:
                devices = adb_client.devices()
            except RuntimeError:
                if attempt < 2:
                    continue
                raise Exception("ADB_ERROR: ppadb не может подключиться после рестарта")

        if not devices:
            if attempt < 2:
                print(f"[ADB] Нет устройств (попытка {attempt+1}/3), рестарт сервера...")
                restart_adb_server()
                time.sleep(3)
                adb_client = Client(host='127.0.0.1', port=5037)
                continue
            raise Exception("ADB_ERROR: No ADB devices connected.")

        if serial:
            device = adb_client.device(serial)
            if not device:
                if attempt < 2:
                    print(f"[ADB] Устройство {serial} не найдено (попытка {attempt+1}/3)...")
                    restart_adb_server()
                    time.sleep(3)
                    adb_client = Client(host='127.0.0.1', port=5037)
                    continue
                raise Exception(f"ADB_ERROR: Device with serial {serial} not found.")
            return device
        else:
            return devices[0]

    raise Exception("ADB_ERROR: connect_adb исчерпал попытки")


def _run_shell_safe(serial, command, timeout=10, retries=3):
    """
    Выполнение shell-команд через safe_adb (с координацией маркеров).
    Если ADB сдох — safe_adb сам рестартнёт сервер и ретрайнет.
    """
    args = ["shell", command]
    try:
        safe_adb(serial, *args, timeout=timeout, retries=retries)
    except RuntimeError as e:
        err_str = str(e)
        if "исчерпаны попытки" in err_str:
            raise Exception(f"ADB_TIMEOUT: Command '{command}' timed out on {serial}")
        raise Exception(f"ADB_ERROR: Command failed: {err_str}")


def tap(device, x, y):
    _run_shell_safe(device.serial, f"input tap {x} {y}", timeout=5)
    time.sleep(0.5)


def swipe(device, x1, y1, x2, y2, duration=500):
    timeout_seconds = int((duration / 1000) + 5)
    _run_shell_safe(
        device.serial,
        f"input swipe {x1} {y1} {x2} {y2} {duration}",
        timeout=timeout_seconds
    )
    time.sleep(0.5)


def adb_input_text(device, text):
    text = text.replace(" ", "%s").replace("&", "\\&").replace("|", "\\|")
    _run_shell_safe(device.serial, f"input text '{text}'", timeout=15)
    time.sleep(0.5)


def start_app(serial, package_name, activity_name):
    real_serial = serial.serial if hasattr(serial, 'serial') else serial
    try:
        safe_adb(real_serial, "shell", "am", "start", "-n",
                 f"{package_name}/{activity_name}", timeout=10, retries=3)
    except RuntimeError:
        raise Exception("ADB_TIMEOUT: start_app timed out")


def take_screenshot(device, filename=None):
    """
    Делает скриншот через safe_adb с полноценным ADB-восстановлением.
    """
    # 1. Папка screenshots
    base_dir = os.getcwd()
    screenshots_dir = os.path.join(base_dir, "screenshots")

    if not os.path.exists(screenshots_dir):
        try:
            os.makedirs(screenshots_dir)
        except OSError:
            pass

    # 2. Имя файла
    if filename is None:
        filename = f"screenshot_{device.serial}.png"

    full_path = os.path.join(screenshots_dir, filename)

    # 3. Делаем скриншот (через safe_adb с ретраями и координацией)
    serial = device.serial
    max_attempts = 4

    for attempt in range(1, max_attempts + 1):
        try:
            # Проверяем что девайс жив перед скриншотом
            if attempt > 1 and not is_online(serial):
                print(f"[SCREENSHOT] {serial} оффлайн, рестарт ADB...")
                restart_adb_server()
                time.sleep(5)
                if not is_online(serial):
                    print(f"[SCREENSHOT] {serial} всё ещё оффлайн после рестарта")
                    if attempt < max_attempts:
                        time.sleep(3)
                        continue
                    raise Exception(f"ADB_TIMEOUT: Screenshot failed — {serial} offline")

            with open(full_path, "wb") as f:
                result = subprocess.run(
                    [ADB_EXEC, "-s", serial, "exec-out", "screencap", "-p"],
                    stdout=f, timeout=15, capture_output=False, stderr=subprocess.PIPE
                )

            # Проверяем что файл не пустой
            if os.path.exists(full_path) and os.path.getsize(full_path) > 100:
                return full_path

            print(f"[SCREENSHOT] Файл пустой/маленький (попытка {attempt}/{max_attempts})")

        except subprocess.TimeoutExpired:
            print(f"[SCREENSHOT] Таймаут (попытка {attempt}/{max_attempts})")
        except subprocess.CalledProcessError as e:
            print(f"[SCREENSHOT] Ошибка процесса (попытка {attempt}/{max_attempts}): {e}")
        except OSError as e:
            print(f"[SCREENSHOT] Ошибка файла (попытка {attempt}/{max_attempts}): {e}")

        # Между попытками — рестарт ADB если девайс потерян
        if attempt < max_attempts:
            if not is_online(serial):
                print(f"[SCREENSHOT] Девайс потерян, рестарт ADB...")
                restart_adb_server()
                time.sleep(5)
            else:
                time.sleep(2)

    raise Exception(f"ADB_TIMEOUT: Screenshot failed after {max_attempts} retries")


def find_template(screenshot_path, template_path, threshold=0.7):
    """Ищет шаблон на скриншоте."""
    screenshot = cv2.imread(screenshot_path, cv2.IMREAD_GRAYSCALE)
    template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)

    if screenshot is None:
        raise Exception(f"Could not load screenshot: {screenshot_path}")
    if template is None:
        raise Exception(f"Could not load template: {template_path}")

    result = cv2.matchTemplate(screenshot, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, _ = cv2.minMaxLoc(result)

    return max_val >= threshold
