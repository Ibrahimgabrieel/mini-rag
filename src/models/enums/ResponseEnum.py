from enum import Enum


class ResponseEnum(Enum):
    FILE_TYPE_NOT_SUPPORTED = "File type not allowed"
    FILE_SIZE_EXCEEDS_LIMIT = "File size exceeds the maximum limit"

    FILE_UPLOAD_SUCCESS = "File uploaded successfully"
    FILE_UPLOAD_FAILED = "File upload failed"

    FILE_VALIDATION_SUCCESS = "File validation successful"

    FILE_PROCESSING_SUCCESS = "File processing successful"
    FILE_PROCESSING_FAILED = "File processing failed"
