from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from threading import Thread
import uvicorn
import webview
import config
import os

from routers.convert import router as convert_router
from utils import path_manager
from web_api import Api

app = FastAPI()
app.mount("/static", StaticFiles(directory=str(config.STATIC_DIR)), name="static")
templates = Jinja2Templates(directory=str(config.TEMPLATES_DIR))
app.include_router(convert_router)


@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse(
        request, "index.html", {"request": request, "default_path": path_manager.get_save_path()}
    )


def run_fastapi():
    uvicorn.run(app, host="127.0.0.1", port=8080)


if __name__ == "__main__":
    os.makedirs(config.SAVE_DIR, exist_ok=True)
    path_manager.create_save_file()
    path_manager.set_save_path(config.SAVE_DIR, "app")
    fastapi_thread = Thread(target=run_fastapi, daemon=True).start()
    api = Api()

    webview.create_window(
        title="PDF2IMAGE", 
        url="http://127.0.0.1:8080/",
        width=560,
        height=700,
        resizable=False,
        js_api= api
    )
    webview.start()
