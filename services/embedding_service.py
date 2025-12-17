# from langchain.embeddings import OpenAIEmbeddings
# from typing import List
# from langchain_core.documents import Document

# class EmbeddingService:
#     def __init__(self):
#         self.embedding_model = OpenAIEmbeddings()

#     def embed_documents(self, docs: List[Document]):
#         texts = [doc.page_content for doc in docs]
#         embeddings = self.embedding_model.embed_documents(texts)
#         return embeddings
