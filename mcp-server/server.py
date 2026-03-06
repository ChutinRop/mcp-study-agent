from fastapi import FastAPI, Query
from pydantic import BaseModel
import os

# Importamos nuestro nuevo Agente
from agent.study_agent import StudyAgent

app = FastAPI()

# Definimos el modelo de entrada para el Agente
class StudyRequest(BaseModel):
    filename: str
    mode: str  # summary o flashcards

@app.get("/")
def root():
    return {"message": "MPC esta trotando"}

@app.get("/tools/list_documents")
def list_documents():
    datah_path = os.path.join(os.getcwd(), "data")

    if not os.path.exists(datah_path):
        return {"error": "No hay nada aqui we"}
    
    files = os.listdir(datah_path)
    return {
            "tool": "list_documents",
            "count": len(files),
            "documents": files
            }

@app.get("/tools/read_document")
def read_document(filename: str = Query(..., description="Nombre del documento a leer")):
    data_path = os.path.join(os.getcwd(), "data")
    file_path = os.path.join(data_path, filename)

    if not os.path.exists(file_path):
        return {"error": f"El documento '{filename}' nosta we"}
    
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
        
        return {
            "tool": "read_document",
            "filename": filename,
            "length": len(content),
            "content": content
        }
    except Exception as e:
        return {"error": str(e)}

# --- NUEVA SECCIÓN: AGENTE AGÉNTICO ---

@app.post("/agent/study")
def study_endpoint(request: StudyRequest):
    """
    Endpoint que invoca al Agente de estudio.
    El agente decidirá usar la tool 'read_document' internamente.
    """
    # Instanciamos al agente pasándole la función de la tool que ya tienes
    # Esto demuestra cómo el agente usa las tools MCP existentes.
    agent = StudyAgent(read_tool_func=read_document)
    
    result = agent.process_request(
        filename=request.filename, 
        mode=request.mode
    )
    
    return result