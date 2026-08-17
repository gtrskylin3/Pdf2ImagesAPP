from pathlib import Path
from fastapi import APIRouter
import json 
from utils import set_path

from config import BASE_DIR

router = APIRouter()


@router.post("/")
def set_save_path(
    path: Path
):
    set_path.set_save_path(path, "user")
