import re
from typing import List
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentSplitter:
    def __init__(self):
        self.html_splitter = RecursiveCharacterTextSplitter(
            chunk_size=600,
            chunk_overlap=100
        )

        self.spec_splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=150
        )

    def split(self, docs: List[Document]) -> List[Document]:
        split_docs = []

        split_docs.extend(self._split_html_docs(docs))
        split_docs.extend(self._split_css_docs(docs))
        split_docs.extend(self._split_spec_docs(docs))

        return split_docs

    def _split_html_docs(self, docs: List[Document]) -> List[Document]:
        split_docs = []

        for doc in docs:
            if doc.metadata.get("file_type") == "html":
                chunks = self.html_splitter.split_text(doc.page_content)
                for chunk in chunks:
                    split_docs.append(
                        Document(
                            page_content=chunk,
                            metadata=doc.metadata
                        )
                    )
        return split_docs

    def _split_css_docs(self, docs: List[Document]) -> List[Document]:
        split_docs = []

        for doc in docs:
            if doc.metadata.get("file_type") == "css":
                blocks = re.findall(r'[^}]+}', doc.page_content)
                for block in blocks:
                    split_docs.append(
                        Document(
                            page_content=block.strip(),
                            metadata=doc.metadata
                        )
                    )
        return split_docs

    def _split_spec_docs(self, docs: List[Document]) -> List[Document]:
        split_docs = []

        for doc in docs:
            if doc.metadata.get("file_type") == "spec":
                chunks = self.spec_splitter.split_text(doc.page_content)
                for chunk in chunks:
                    split_docs.append(
                        Document(
                            page_content=chunk,
                            metadata=doc.metadata
                        )
                    )
        return split_docs
