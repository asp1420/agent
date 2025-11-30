from fastapi import (
    APIRouter,
    UploadFile,
    HTTPException,
    status
)
from core.helpers.vector import (
    add_description_vector_store,
)
from core.messages import rmsg, emsg
from core.conts import docs
from models.vector import VectorResponse
from utils.files import extract_http_document_data


router = APIRouter(
    prefix='/vectors',
    tags=['Vector database']
)


@router.post(
    '/description',
    summary=docs.DESCRIPTION_SUMMARY,
    description=docs.DESCRIPTION_DESCRIPTION,
    response_model=VectorResponse
)
async def description(
    collection_name: str,
    document: UploadFile
) -> VectorResponse:
    if not collection_name:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=emsg.INVALID_COLLECTION_NAME
        )
    if not document:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=emsg.INVALID_FILE_NAME
        )
    data = await extract_http_document_data(
        document=document
    )
    add_description_vector_store(
        collection_name=collection_name,
        data=data
    )
    return VectorResponse(response=rmsg.DOCUMENT_ADDED_SUCCESSFUL)
