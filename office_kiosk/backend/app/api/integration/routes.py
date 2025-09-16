from datetime import timedelta
from typing import List
from app.core import security
from app.core.config import settings
from app.database.base import get_db
from app.utils.messages import Message
from fastapi import APIRouter, Depends, HTTPException, status , UploadFile,File,Query
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from . import services
import pandas as pd
from fastapi.responses import FileResponse
from app.api.user.schemas import User
from pathlib import Path
import os
import sys
import signal
# Create API Router Instance
router = APIRouter()

@router.get("/iaq", response_model=dict)
def read_total_count(db: Session = Depends(get_db)):
    try:
        latest_data = services.get_latest_iaq(db)
        if latest_data:
            return latest_data
        else:
            raise HTTPException(status_code=404, detail="No IAQ data found.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

  


# Get all Inventorys
@router.get("/count", response_model=dict)
def read_total_count( db: Session = Depends(get_db)):
    try:
        count = services.get_office_count(db)
        return count
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@router.get("/meeting/count", response_model=dict)
def read_total_count( db: Session = Depends(get_db)):
    try:
        count = services.get_meeting_count(db)
        return count
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))