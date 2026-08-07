from datetime import datetime, timedelta, timezone
from fastapi import HTTPException, status, Depends

from app import database, models, schemas

from fastapi.security import (
    HTTPBearer,
    OAuth2PasswordBearer,
    HTTPAuthorizationCredentials,
)
from typing import Annotated
import os
import jwt
from pydantic import ValidationError
from sqlalchemy.orm import Session
from pydantic import BaseModel

from jwt.exceptions import InvalidTokenError


SECRET_KEY = os.environ.get("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
# REFRESH_TOKEN_EXPIRE_DAYS_WEB = 60
REFRESH_TOKEN_EXPIRE_DAYS_MOBILE = 120

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="user/login")

refresh_token_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/user/refresh")


def create_access_token(data: dict):
    to_encode = data.copy()
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    expire = datetime.now(timezone.utc) + access_token_expires
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    # user_id = data["sub"]
    # Store the access token in Redis

    return encoded_jwt


# def create_refresh_token_web(data: dict):
#     to_encode = data.copy()
#     refresh_token_expires = timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS_WEB)
#     expire = datetime.now(timezone.utc) + refresh_token_expires
#     to_encode.update({"exp": expire})
#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

#     user_id = data["sub"]
#     # Store the access token in Redis
#     return encoded_jwt


def create_refresh_token_mobile(data: dict):
    to_encode = data.copy()
    refresh_token_expires = timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS_MOBILE)
    expire = datetime.now(timezone.utc) + refresh_token_expires
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    user_id = data["sub"]
    # Store the access token in Redis
    return encoded_jwt


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)], db: Session = Depends(database.get_db),
):
    print("2")
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    print("3")
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        mobile: str = payload.get("mobile")
        token_version = payload.get("token_version")
        user_id: str = payload.get("sub")
        scope: str = payload.get("scope")
        role: str = payload.get("role")
        iss: str = payload.get("iss")
        tenant_id: str = payload.get("tenant_id")
        print("4")
        print(mobile)
        print(user_id)
        if mobile is None or user_id is None:
            raise credentials_exception
        print("5")

        user = (
            db.query(models.User)
            .filter(
                models.User.mobile == mobile,
                models.User.user_id == user_id,
                # models.User.token_version == token_version,
            )
            .first()
        )


        #  verify token number , used for checking if token is new or not

        if user is None:
          raise credentials_exception 

        # if user.token_version != token_version :
        #    raise credentials_exception 
        


        # Check version in Redis

        # stored_version = redis_client.get(f"token_version:{user_id}")

        # if token_version != int(stored_version.decode()):
            # raise credentials_exception

        # if user is None:
        #     raise credentials_exception

        # print(
        #     schemas.TokenData(
        #         user_id=user_id, mobile=mobile, role=role, scope=scope, iss=iss
        #     )
        # )
        print("1")
        return schemas.TokenData(
            user_id=user_id,
            mobile=mobile,
            role=role,
            scope=scope,
            iss=iss,
            tenant_id=tenant_id,
        )

    except (InvalidTokenError, ValidationError):
        raise credentials_exception
    

def get_current_admin(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if current_user.role != models.RoleEnum.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access only",
        )
    return current_user


def verify_refresh_token_user(
    refresh_token: Annotated[str, Depends(refresh_token_scheme)],
    db: Session = Depends(database.get_db),
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Not a valid refresh token",
    )
    try:
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        # mobile: str = payload.get("mobile")
        # token_version = payload.get("token_version")
        # user_id: str = payload.get("sub")
        # scope: str = payload.get("scope")
        # role: str = payload.get("role")

        mobile: str = payload.get("mobile")
        token_version = payload.get("token_version")
        user_id: str = payload.get("sub")
        scope: str = payload.get("scope")
        role: str = payload.get("role")
        iss: str = payload.get("iss")
        tenant_id: str = payload.get("tenant_id")
        if mobile is None or user_id is None:
            raise credentials_exception

        user = (
            db.query(models.User)
            .filter(
                models.User.mobile == mobile,
                models.User.user_id == user_id,
                # models.User.token_version == token_version,
            )
            .first()
        )


        #  verify token number , used for checking if token is new or not

        if user is None:
          raise credentials_exception 

        # if user.token_version != token_version :
        #    raise credentials_exception 

       

        return schemas.TokenData(user_id=user_id, mobile=mobile,
                                  role=role, scope=scope,
                                    iss=iss, tenant_id=tenant_id)

    except (InvalidTokenError, ValidationError):
        raise credentials_exception


