from fastapi import FastAPI
from threading import Thread
import uvicorn
import webview 
import config
import os

from utils import set_path
from routers.convert import router as convert_router


app = FastAPI()

app.include_router(convert_router)

def run_fastapi():
    uvicorn.run(app, host="127.0.0.1", port=8080)


if __name__ == "__main__":
    fastapi_thread = Thread(target=run_fastapi, daemon=True).start()
    os.makedirs(config.SAVE_DIR, exist_ok=True)
    set_path.set_save_path(config.SAVE_DIR, "app")

    webview.create_window(
        title="PDF2IMAGE", 
        url="http://127.0.0.1:8080/docs",
        width=800,
        height=600,
        resizable=False
    )
    webview.start()