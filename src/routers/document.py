import os
from uuid import uuid4
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from src.config.settings import settings
from src.schemas.document import CreateDocument, DocumentResponse
from src.services.documents import DocumentService
from src.utils.file_extractor import extract_text_from_file
from src.utils.dependecies import get_current_user_id

router = APIRouter(prefix="/document", tags=["Documents"])

@router.post("/", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...),
    user_id: str = Depends(get_current_user_id),
    service: DocumentService = Depends(DocumentService),
):
    try:
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
        file_name = f"{uuid4()}_{file.filename}"
        file_path = os.path.join(settings.UPLOAD_DIR, file_name)

        with open(file_path, "wb") as f:
            f.write(await file.read())

        text = extract_text_from_file(file_path)
        if not text:
            raise HTTPException(status_code=400, detail="Failed to extract text")

        doc_payload = CreateDocument(
            id=uuid4(),
            name=file_name,
            user_id=user_id
        )

        return service.process_document(doc_payload, text, file_name)

    except Exception as e:
        raise HTTPException(500, f"Document upload failed: {str(e)}")
