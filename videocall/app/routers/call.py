from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas, token, database
from app.repository import call


router =APIRouter()

@router.post("/call/request")
async def request_call(request: schemas.CallRequest, token_data: schemas.TokenData =Depends(token.get_current_user), db :Session =(Depends(database.get_db))):

    return await call.request_call(request, token_data=token_data ,db=db)

@router.post("/call/accept")
async def accept_call(request: schemas.AcceptCall, db :Session =(Depends(database.get_db))):

    return await call.accept_call(request=request, db=db)

@router.post("/call/reject")
async def reject_call(request: schemas.RejectCall, db :Session =(Depends(database.get_db))):

    return await call.reject_call(request=request, db=db)

@router.post("/call/ended")
async def ended_call(request: schemas.EndedCall, db :Session =(Depends(database.get_db))):

    return await call.ended_call(request=request, db=db)

@router.get("/get/all/calls")
def getcalls(token_data: schemas.TokenData =Depends(token.get_current_user), db: Session=Depends(database.get_db)):

    return call.getcalls(token_data=token_data, db=db)

@router.get("/user/status/{user_id}")
def userStatus(user_id:str):
    return call.userStatus(user_id=user_id)