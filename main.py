from fastapi import FastAPI,UploadFile, File
from services.file_service import FileService
from services.knowledge_service import KnowledgeService
from typing import List
from services.vector_store_service import VectorStoreService
from dotenv import load_dotenv
load_dotenv()

app=FastAPI()
vector_service = VectorStoreService(collection_name="qa_knowledge")

@app.get("/alive")
def is_alive():
    return "alive running"

@app.post("/build")
def build_knowledge(files: List[UploadFile] = File(...)):
    paths = FileService.save_files(files)

    service = KnowledgeService(vector_service)
    result = service.build(paths)

    return {
        "status": "knowledge_base_built",
        "stats": result
    }

@app.post("/generate_Testcases")
def generate_test_cases():
    pass

@app.post("/generate_selenium_scripts")
def generate_selenium_scripts():
    pass