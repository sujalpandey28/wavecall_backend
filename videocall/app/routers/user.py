
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app import database, schemas, token
from app import schemas
from app.repository import user


router =APIRouter()


@router.post("/create/user")
def create_user(request:schemas.Create_User,db:Session=Depends(database.get_db)):
    return user.create_user(request=request,db=db)

@router.post("/user/login")
def create_user_login(
    form_data: schemas.Login_User,
    # form_data: OAuth2PasswordRequestForm = Depends(),
    db:Session=Depends(database.get_db)):
    return user.login_user(request=form_data,db=db)

# @router.patch("/update/user/{user_id}")
# def update_user(
#     user_id:str,
#     # token_data: Annotated[schemas.TokenData, Depends(token.get_current_user)],
#     request :schemas.Update_User,
#     db:Session=Depends(database.get_db),

# ): 
#     return user.update_user(
#         # token_data=token_data,
#                             request=request, db=db,user_id= user_id)

# @router.patch("/update/admin")
# def update_role(
#     token_data: Annotated[schemas.TokenData, Depends(token.get_current_user)],
#     request: schemas.Update_admin,
#     db:Session=Depends(database.get_db),
# ):
#     return user.update_role(token_data=token_data,request=request, db=db)

@router.get("/get/user")
def get_user(token_data: Annotated[schemas.TokenData, Depends(token.get_current_user)], db:Session=Depends(database.get_db),):
    return user.get_user(token_data=token_data,db=db)

# @router.get("/get/user/all")
# def get_all_user(token_data: Annotated[schemas.TokenData, Depends(token.get_current_user)], db:Session=Depends(database.get_db)):
#     # users = db.query(User).filter(User.user_id != token_data.user_id).all()
#     current_user = db.query(models.User).filter(
#         models.User.user_id == token_data.user_id
#     ).first()

#     users = db.query(models.User).filter(
#         (models.User.user_id != token_data.user_id) &
#         (models.User.is_gender != current_user.is_gender)
#     ).all()
    return users

@router.get("/get/user/refresh")
def post(request: schemas.Refresh_Token, db: Session = Depends(database.get_db)):
    return user.refresh_token(request, db)

@router.get("/get/all/users", response_model=list[schemas.UserResponse])
def getusers(token_data: Annotated[schemas.TokenData, Depends(token.get_current_user)], db: Session = Depends(database.get_db)):
    return user.get_users(token_data, db)


