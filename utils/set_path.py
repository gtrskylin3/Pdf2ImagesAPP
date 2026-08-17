import json
from pathlib import Path
from config import BASE_DIR

def set_save_path(path, source) -> None:
    with open(BASE_DIR / 'settings.json', "r") as f:
        data = json.load(f)

    if data.get("isUserPath", False) and source == "app":
        return
    data["SaveDir"] = str(path)
    if source == "user":
        data["isUserPath"] = True
    elif source == "app":
        data["isUserPath"] = False

    Path(path).mkdir(parents=True, exist_ok=True)
    with open(BASE_DIR / "settings.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
