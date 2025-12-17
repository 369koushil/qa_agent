from langchain_community.document_loaders import UnstructuredHTMLLoader
from loaders.base import BaseLoader

class HTMLLoader(BaseLoader):
    def load(self, path):
        loader = UnstructuredHTMLLoader(path)
        docs = loader.load()

        for d in docs:
            d.metadata.update({
                "file_type": "html",
                "source": path
            })
        return docs
