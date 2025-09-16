from sqlalchemy.orm import Session,joinedload
from fastapi import HTTPException, status
from . import schema
from app.api.integration.models import IaqModel,FootfallModel
from datetime import datetime, time
import json
 
def get_latest_iaq(db: Session):
    latest_record = db.query(IaqModel.data).order_by(IaqModel.created_at.desc()).first()
    if latest_record:
        return json.loads(latest_record[0])  # Convert the string to JSON
    return None
 
 
def get_office_count(db: Session):
    today_start = datetime.combine(datetime.today(), time.min)
    today_end = datetime.combine(datetime.today(), time.max)
   
    # Log the range for debugging
    print(f"Today Start: {today_start}, Today End: {today_end}")
   
    # Query for entries
    entrance_in_count = db.query(FootfallModel).filter(
        FootfallModel.location == "entrance",
        FootfallModel.data.like("%ENTRY%"),  
        FootfallModel.created_at.between(today_start, today_end)
    ).count()
   
    # Query for exits
    entrance_out_count = db.query(FootfallModel).filter(
        FootfallModel.location == "entrance",
        FootfallModel.data.like("%EXIT%"),
        FootfallModel.created_at.between(today_start, today_end)
    ).count()
 
    occupied_count = entrance_in_count - entrance_out_count
    return {
        'office_in': entrance_in_count,
        'office_out': entrance_out_count,
        'occupied_count' : occupied_count
    }
 
 
 
def get_meeting_count(db: Session):
    today_start = datetime.combine(datetime.today(), time.min)
    today_end = datetime.combine(datetime.today(), time.max)
   
    # Log the range for debugging
    print(f"Today Start: {today_start}, Today End: {today_end}")
   
    # Query for entries
    entrance_in_count = db.query(FootfallModel).filter(
        FootfallModel.location == "meetingroom",
        FootfallModel.data.like("%ENTRY%"),  
        FootfallModel.created_at.between(today_start, today_end)
    ).count()
   
    # Query for exits
    entrance_out_count = db.query(FootfallModel).filter(
        FootfallModel.location == "meetingroom",
        FootfallModel.data.like("%EXIT%"),  
        FootfallModel.created_at.between(today_start, today_end)
    ).count()
    occupied_count = entrance_in_count - entrance_out_count
    # Return results
    return {
        'meetingroom_in': entrance_in_count,
        'meetingroom_out': entrance_out_count,
        'occupied_count' : occupied_count
    }