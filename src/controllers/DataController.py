import os

from .BaseController import BaseController
from fastapi import UploadFile
from .ProjectController import ProjectController
import regex
import os
from models.enums.ResponseEnum import ResponseEnum


class DataController(BaseController):

    def __init__(self):
        super().__init__()
        self.size_scale = 1048576

    def validate_upload_file(self, file: UploadFile):
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseEnum.FILE_TYPE_NOT_SUPPORTED.value

        if file.size > self.app_settings.FILE_MAX_SIZE * self.size_scale:
            return False, ResponseEnum.FILE_SIZE_EXCEEDS_LIMIT.value

        return True, ResponseEnum.FILE_UPLOAD_SUCCESS.value

    def generate_unique_filename(self, original_filename: str, project_id: str) -> str:
        random_filename = self.generate_random_string()

        project_path = ProjectController().get_project_path(project_id=project_id)
        clean_filename = self.get_clean_file_name(original_filename)
        new_file_path = os.path.join(
            project_path, f"{random_filename}_{clean_filename}")

        while os.path.exists(new_file_path):
            random_filename = self.generate_random_string()
            new_file_path = os.path.join(
                project_path, f"{random_filename}_{clean_filename}")

        return new_file_path, random_filename + "_" + clean_filename

    def get_clean_file_name(self, original_filename: str) -> str:
        # Remove any unwanted characters from the filename

        clean_filename = regex.sub(r'[^\w.-]', '_', original_filename.strip())
        clean_filename = clean_filename.replace(
            " ", "_")  # Replace spaces with underscores
        return clean_filename
