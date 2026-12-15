
import os

from .BaseController import BaseController
from .ProjectController import ProjectController

from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader
)
from langchain.text_splitter import RecursiveCharacterTextSplitter

from models.enums.ProcessingEnum import ProcessingEnum


class ProcessController(BaseController):

    def __init__(self, project_id: str):
        super().__init__()

        self.project_id = project_id
        self.project_path = ProjectController().get_project_path(
            project_id=project_id
        )

    def get_file_extension(self, file_id: str):
        """
        Get the extension of a given file.
        """
        return os.path.splitext(file_id)[-1].lower()

    def get_file_loader(self, file_id: str):
        """
        Return the appropriate loader based on file extension.
        """

        file_ext = self.get_file_extension(file_id=file_id)
        file_path = os.path.join(self.project_path, file_id)
        print("File ID:", file_id)
        print("File extension:", file_ext)
        print("File path:", file_path)
        print("File exists:", os.path.exists(file_path))
        if file_ext == ProcessingEnum.TXT.value:
            return TextLoader(file_path, encoding="utf-8")

        elif file_ext == ProcessingEnum.PDF.value:
            return PyPDFLoader(file_path)

        return None

    def get_file_content(self, file_id: str):
        """
        Load and return the content of a file.
        """

        loader = self.get_file_loader(file_id=file_id)

        if loader is None:
            return None

        documents = loader.load()

        return documents

    def process_file_content(
        self,
        file_content: list,
        file_id: str,
        chunk_size: int = 100,
        overlap_size: int = 20
    ):
        """
        Split document content into smaller chunks.
        """

        if not file_content:
            return []

        if chunk_size <= 0:
            raise ValueError("chunk_size must be greater than zero")

        if overlap_size < 0 or overlap_size >= chunk_size:
            raise ValueError(
                "overlap_size must be non-negative and smaller than chunk_size"
            )

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=overlap_size,
            length_function=len,
        )

        file_content_texts = [
            rec.page_content for rec in file_content
        ]

        file_content_metadata = [
            rec.metadata for rec in file_content
        ]

        chunks = text_splitter.create_documents(
            file_content_texts,
            metadatas=file_content_metadata
        )

        return chunks
