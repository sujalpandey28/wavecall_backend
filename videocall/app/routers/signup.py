from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import schemas, database
from app.repository import signup


router =APIRouter()

@router.post("/signup/name")
def signup_name(request:schemas.signup_name, db:Session=Depends(database.get_db)):
    return signup.signup_name(request=request,db=db)

@router.post("/signup/email/{user_id}")
def signup_email(user_id: str, request:schemas.signup_email, db:Session=Depends(database.get_db)):
    return signup.signup_email(user_id=user_id, request=request, db=db)

@router.post("/signup/password/{user_id}")
def signup_password(user_id: str, request:schemas.signup_password, db:Session=Depends(database.get_db)):
    return signup.signup_password(user_id=user_id, request=request, db=db)

@router.post("/signup/profileGender/{user_id}")
def signup_profileGender(user_id: str, request:schemas.signup_profileGender, db:Session=Depends(database.get_db)):
    return signup.signup_profileGender(user_id=user_id, request=request, db=db)
