import os
from loaders.html_loader import HTMLLoader
from loaders.css_loader import CSSLoader
from loaders.pdf_loader import PDFLoader


class LoaderFactory:

    loaders = {
        ".html": HTMLLoader,
        ".css": CSSLoader,
        ".pdf": PDFLoader
    }

    @staticmethod
    def get_loader(file_path):
        ext = os.path.splitext(file_path)[1].lower()
        loader_cls = LoaderFactory.loaders.get(ext)
        return loader_cls() if loader_cls else None
