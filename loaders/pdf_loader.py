from langchain_community.document_loaders import PyPDFLoader
from loaders.base import BaseLoader

class PDFLoader(BaseLoader):
    def load(self,path):
        loader=PyPDFLoader(path)
        docs=loader.load()
        
        for d in docs:
            d.metadata.update(
                {
                "file_type": "spec",
                "source": path
                }
            )
        return docs