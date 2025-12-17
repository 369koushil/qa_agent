import os
from fastapi import UploadFile
from typing import List

UPLOAD_DIR = "storage/uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

class FileService:

    @staticmethod
    def save_files(files: List[UploadFile]) -> list[str]:
        paths = []

        for file in files:
            path = os.path.join(UPLOAD_DIR, file.filename)
            with open(path, "wb") as f:
                f.write(file.file.read())
            paths.append(path)

        return paths
