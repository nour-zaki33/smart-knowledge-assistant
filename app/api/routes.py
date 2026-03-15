from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
from app.services.document_service import DocumentService
from app.services.rag_service import RAGService
from app.config import DATA_DIR
from app.api.schemas import QuestionRequest

router = APIRouter()

doc_service = DocumentService()
rag_service = RAGService()


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        ALLOWED_EXTENSIONS = {".pdf", ".txt", ".docx"}
        file_ext = Path(file.filename).suffix.lower()

        if file_ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(status_code=400, detail="Only PDF, TXT, DOCX files are allowed")
        
        file_path = DATA_DIR / file.filename
        
        with open(file_path, "wb") as f:
            f.write(await file.read())
        
        doc_service.process_document(file_path)
        
        return JSONResponse(status_code=200, content={
            "success": True,
            "message": "Document processed successfully",
            "filename": file.filename
        })
    
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ask")
async def ask_question(request: QuestionRequest):
    try:
        if not request.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        result = rag_service.ask(request.question)
        
        return JSONResponse(status_code=200, content={
            "success": True,
            "question": request.question,
            "answer": result
        })
    
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.delete("/reset")
async def reset_vector_store():
    try:
        doc_service.vector_store.reset()
        return JSONResponse(status_code=200, content={
            "success": True,
            "message": "Vector store cleared"
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/documents")
async def list_documents():
    try:
        files = list(DATA_DIR.glob("*"))
        documents = [
            f.name for f in files
            if f.suffix in {".pdf", ".txt", ".docx"}
        ]
        return JSONResponse(status_code=200, content={
            "success": True,
            "documents": documents,
            "count": len(documents)
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))