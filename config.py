from pathlib import Path
import sys

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys._MEIPASS)
else:
    BASE_DIR = Path(__file__).parent.resolve()

if getattr(sys, 'frozen', False):
    SETTINGS_DIR = Path(sys.executable).parent.resolve()
else:
    SETTINGS_DIR = Path(__file__).parent.resolve()

SAVE_DIR = Path.home() / "Desktop" / "Converted"
SETTINGS_FILE_PATH = SETTINGS_DIR / "settings.json"
TEMPLATES_DIR = BASE_DIR / "jinja" / "templates"
STATIC_DIR = BASE_DIR / "jinja" / "static"