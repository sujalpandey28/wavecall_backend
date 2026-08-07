import time
import random
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app import hashing,schemas,models, token


def generate_unique_id(length=12):
    # characters = string.ascii_letters + string.digits
    # unique_id = ''.join(random.choices(characters, k=length))
    # return unique_id

    # Get the current timestamp in milliseconds
    timestamp = int(time.time() * 1000)

    # Generate a random number
    random_number = random.randint(0, 2**20 - 1)  # random 20-bit number

    # Combine timestamp and random number
    combined = (timestamp << 20) | random_number

    # Convert to hexadecimal and ensure it is 10 characters long
    unique_id = hex(combined)[-10:]

    return unique_id

def create_user(request:schemas.Create_User, db:Session):
    user_created= models.User(
        user_id =generate_unique_id(),
        username = request.username,
        first_name = request.first_name,
        last_name = request.last_name,
        email = request.email,
        password =hashing.get_password_hash(request.password),
        mobile = request.mobile,
        gender =request.gender,
        # role = request.role
    )
    db.add(user_created)
    db.commit()
    db.refresh(user_created) 
    return  user_created

# def update_user(request:schemas.Update_User, db:Session,
#                 # token_data:schemas.TokenData,
#                 user_id:str):

#     # if token_data.role!="admin":
#     #     raise HTTPException(status_code=403, detail="Admin access required")
    
#     user= db.query(models.User).filter(models.User.user_id == user_id).first()
#     if not user:
#         raise HTTPException(status = "404", detail = "User not found")
    
#     # if request.fir is not None:
#     #     user. = request.user_name

#     if request.password is not None:
#         user.password = hashing.get_password_hash(request.password),

#     if request.role is not None:
#         user.role = request.role

#     # if request.is_active is not None:
#     #     user.is_active = request.is_active

#     if request.is_deleted is not None:
#         user.is_deleted = request.is_deleted

#     if request.mobile is not None:
#         user.mobile = request.mobile

#     db.commit()
#     return {"success":True,
#             "details":user.first_name

#             }

# def update_role(request:schemas.Update_admin, db:Session, token_data:schemas.TokenData):
    
#     user= db.query(models.User).filter(models.User.user_id == token_data.user_id).first()
#     if not user:
#         raise HTTPException(status = "404", detail = "User not found")
    
#     if request.role is not None:
#         user.role = request.role

#     db.commit()
#     return {"success":True,
#             "details":user.role
#             }

def login_user(request:schemas.Login_User, db:Session):
    # user= db.query(models.User).filter(models.User.user_name == request.username).first()
    user= db.query(models.User).filter((models.User.username == request.username) | (models.User.mobile == request.username),models.User.is_deleted == False).first()
    if not user:
        print("User does not exist")
        raise HTTPException(status_code=400, detail="User does not exist")
    # from app.repository.onboarding import get_or_create_profile
    # profile = get_or_create_profile(db, user.user_id)

    if hashing.verify_password(request.password, user.password):
        token_data = {
            "sub" : user.user_id,
            "mobile" : user.mobile,
            # "role" : "user",
            "role" : user.role,
            "gender" : user.gender,
            "scope" : "read:write",
            "tenant_id" : "-1",
            "email" : user.email,
            # "token_version" : user.token_version,
            "iss" : "videocall"
        }
        access_token = token.create_access_token(data=token_data)
        refresh_token = token.create_refresh_token_mobile(data=token_data)
      # create refresh token


        return {
            "success" : True,
            "access_token" : access_token,
            "refresh_token" : refresh_token,
            # "onboarding_step": profile.onboarding_step,  # ✅ Add this
            # "is_onboarding_complete": profile.onboarding_step >= 3, 
            "data" : {
                "user_id":user.user_id,
                "email" : user.email,
                "first_name":user.first_name,
                "last_name" : user.last_name,
                "gender" : user.gender,
                "mobile" : user.mobile,
                "tenant_id" : "-1",
                "role": user.role
            }
        }

    else :
        raise HTTPException(status_code=400, detail="Incorrect username or password")


def get_user(token_data:schemas.TokenData, db:Session):
    user= db.query(models.User).filter(models.User.user_id == token_data.user_id).first()
    if not user:
        raise HTTPException(status_code=404 , detail="user not found")
    return {
        "user_id":user.user_id,
        "username":user.username,
        "first_name":user.first_name,
        "last_name":user.last_name,
        "email":user.email,
        "mobile":user.mobile,
        "gender":user.gender,
        "created_at":user.created_at,
        "role": user.role,
    }

def get_users(
    token_data:schemas.TokenData,
    db: Session,
):
    user = db.query(models.User).filter(models.User.user_id == token_data.user_id).first()
    if not user:
        raise HTTPException(
        status_code=404,
        detail="User not found"
    )
    users = db.query(models.User).filter(models.User.user_id != user.user_id).all()
    
    return users

def refresh_token(request: schemas.Refresh_Token, db: Session):
    refresh_token = request.refresh_token

    # print("refresh token received:", refresh_token)

    # check if the refresh token is valid

    user_id = token.verify_refresh_token_user(refresh_token, db)

    if not user_id:
        print("invalid refresh token")
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")

    user = db.query(models.User).filter(models.User.user_id == user_id.user_id).first()
    if user is None:
        print("user not found")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found"
        )

    token_data = {
            "sub" : user.user_id,
            "mobile" : user.mobile,
            "role" : "user",
            "scope" : "read:write",
            "tenant_id" : "-1",
            "email" : user.email,
            "token_version" : user.token_version,
            "iss" : "single-mom"
        }
    access_token = token.create_access_token(data=token_data)

    return {"data":{"access_token": access_token, "token_type": "bearer"}}


