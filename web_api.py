from pathlib import Path
import webview
from utils import path_manager


class Api:
    def select_folder(self):
        """Открывает родной проводник Windows для выбора папки"""
        # Проверяем, есть ли открытые окна pywebview
        if not webview.windows:
            return None
            
        # Открываем диалог выбора папки (FOLDER_DIALOG)
        result = webview.windows[0].create_file_dialog(dialog_type=webview.FileDialog.FOLDER)
        
        if result:
            # result возвращается как кортеж строк, берем первый элемент
            chosen_path = result[0]
            # Сразу сохраняем выбранный путь в settings.json через ваш path_manager
            path_manager.set_save_path(Path(chosen_path), "user")
            return chosen_path
        return None