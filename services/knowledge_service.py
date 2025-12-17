from loaders.factory import LoaderFactory
from services.doc_splitter import DocumentSplitter
from services.vector_store_service import VectorStoreService

class KnowledgeService:
    def __init__(self, vectorstore: VectorStoreService):
        self.vectorstore = vectorstore
        self.splitter = DocumentSplitter()

    def build(self, file_paths: list[str]):
        all_docs = []

        for path in file_paths:
            loader = LoaderFactory.get_loader(path)
            if loader:
                all_docs.extend(loader.load(path))

        split_docs = self.splitter.split(all_docs)

        self.vectorstore.add_documents(split_docs)

        return {
            "documents": len(all_docs),
            "chunks": len(split_docs)
        }
