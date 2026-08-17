import os
from pathlib import Path
from typing import List
from fastapi import APIRouter, Depends, Request, UploadFile
from fastapi.templating import Jinja2Templates
import config
from utils import convert, path_manager
import json

from utils.windows import open_explorer 


router = APIRouter()

templates = Jinja2Templates(directory=str(config.TEMPLATES_DIR))
@router.post("/save-path")
def set_save_path(
    path: Path
):
    path_manager.set_save_path(path, "user")


@router.post("/convert")
async def convert_pdf(
    request: Request,
    files: List[UploadFile],
    save_path: str = Depends(path_manager.get_save_path)
):
    success_count = 0
    results = []
    for file in files:
        if not file.filename or (file.filename and not file.filename.endswith(".pdf")):
            continue
        try:
            pdf_bytes = await file.read()
            pdf_name = os.path.splitext(file.filename)[0].replace(' ', '_')
            output_dir = convert.convert_pdf_to_jpg(pdf_bytes, pdf_name, save_path)
            
            results.append(
                {
                    "name" : file.filename,
                    "status": "Конвертация прошла успешно",
                    "success": True,
                    "dir": output_dir
                }
            )
            success_count += 1
        except Exception as e:
            results.append(
                {
                    "name" : file.filename,
                    "status": f"Конвертация завершилась с ошибкой: {e}",
                    "success": False,
                }
            )

        if success_count > 0:
            open_explorer(save_path)

    return templates.TemplateResponse(
        request,
        "index.html", {
        "request": request, 
        "default_path": save_path, 
        "results": results
    })