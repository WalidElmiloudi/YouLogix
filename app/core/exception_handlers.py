from fastapi import FastAPI , Request , status
from fastapi.responses import JSONResponse

from sqlalchemy.exc import DataError , IntegrityError

from app.core.logging import get_logger

logger = get_logger(__name__)

def integrity_error_handler(request : Request , exc : IntegrityError):
    logger.warning("Integrity error on %s %s : %s" , request.method , request.url.path , type(exc.orig).__name__)

    return JSONResponse(
        status_code = status.HTTP_409_CONFLICT,
        content = {"detail" : "This data conflicts with an existing record."}
    )

def data_error_handler(request : Request , exc : DataError):
    logger.warning("Data error on %s %s : %s" , request.method , request.url.path , type(exc.orig).__name__)

    return JSONResponse(
        status_code = 422,
        content = {"detail" : "A value is too long or out of range."}
    )

def register_exception_handlers(app : FastAPI):
    app.add_exception_handler(IntegrityError , integrity_error_handler)
    app.add_exception_handler(DataError , data_error_handler)
