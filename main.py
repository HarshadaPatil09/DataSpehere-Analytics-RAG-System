from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# Routers
from src.routers.auth import router as auth_router
from src.routers.session import router as session_router
from src.routers.chat_history import router as chat_router
from src.routers.document import router as document_router
from src.routers.rag import router as rag_router


app = FastAPI( title="DataSphere Analytics - AI Knowledge Assistant")
        
@app.get("/")
def root():
    return {"message": "DataSphere Analytics - RAG Assistant is running "}

app.include_router(auth_router)
app.include_router(session_router)
app.include_router(document_router)
app.include_router(rag_router)
app.include_router(chat_router)


    

