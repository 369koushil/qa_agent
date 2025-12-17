from langchain_community.document_loaders import TextLoader
from loaders.base import BaseLoader

class CSSLoader(BaseLoader):
    def load(self, path):
        loader = TextLoader(path)
        docs = loader.load()

        for d in docs:
            d.metadata.update({
                "file_type": "css",
                "source": path
            })
        return docs
