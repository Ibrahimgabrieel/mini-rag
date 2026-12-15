
import os

from fastapi import APIRouter, Depends, UploadFile, File, status
from fastapi.responses import JSONResponse
import aiofiles
from helpers.config import get_app_settings, Settings
from controllers.DataController import DataController
from controllers.ProjectController import ProjectController
from models.enums.ResponseEnum import ResponseEnum
import logging

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1", "data"]
)

logger = logging.getLogger("uvicorn.error")


@data_router.post("/upload/{project_id}")
async def upload_file(

    project_id: str,
    file: UploadFile = File(...),
    app_settings: Settings = Depends(get_app_settings)
):

    data_controller = DataController()
    is_valid, result_signal = data_controller.validate_upload_file(
        file=file
    )

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "project_id": project_id,
                "is_valid": is_valid,
                "signal": result_signal
            }
        )

    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path = data_controller.generate_unique_filename(
        original_filename=file.filename,
        project_id=project_id
    )
    try:
        async with aiofiles.open(file_path, 'wb') as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                await f.write(chunk)
    except Exception as e:
        logger.error(f"Error occurred while uploading file: {e}")
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal": ResponseEnum.FILE_UPLOAD_FAILED.value,
            }
        )

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            "project_id": project_id,
            "file_path": file_path
        }
    )
