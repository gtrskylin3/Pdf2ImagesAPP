 
import os


def open_explorer(save_path):
    if os.path.exists(save_path):
        try:
            os.startfile(os.path.normpath(save_path))
        except Exception:
            pass  # Защита на случай, если ОС заблокирует вызов