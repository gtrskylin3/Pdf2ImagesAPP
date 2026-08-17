import json
from pathlib import Path
from config import BASE_DIR, SETTINGS_FILE_PATH

import json
import os
import config 

def create_save_file():
    if os.path.exists(config.SETTINGS_FILE_PATH):
        return
    try:
        config.SETTINGS_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
        default_settings = {
            "save_path": str(config.SAVE_DIR),
            "isUserPath": False,
        }        
        with open(config.SETTINGS_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(default_settings, f, ensure_ascii=False, indent=4)        
    except Exception as e:
        print(f"Не удалось создать файл настроек: {e}")



def set_save_path(path, source) -> None:
    with open(SETTINGS_FILE_PATH, "r") as f:
        data = json.load(f)

    if data.get("isUserPath", False) and source == "app":
        return
    data["SaveDir"] = str(path)
    if source == "user":
        data["isUserPath"] = True
    elif source == "app":
        data["isUserPath"] = False

    Path(path).mkdir(parents=True, exist_ok=True)
    with open(SETTINGS_FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def get_save_path():
    with open(SETTINGS_FILE_PATH, "r") as f:
        data = json.load(f)
    if not data.get("SaveDir"):
        return None
    return data["SaveDir"]