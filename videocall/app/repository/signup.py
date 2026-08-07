from sqlalchemy.orm import Session

from app import models, schemas, hashing
from app.repository.user import generate_unique_id


def signup_name(request:schemas.signup_name, db:Session):
    user_created= models.User(
        user_id =generate_unique_id(),
        first_name = request.first_name,
        last_name = request.last_name,
        username = request.username
    )
    db.add(user_created)
    db.commit()
    db.refresh(user_created) 
    return  user_created

def signup_email(user_id: str, request:schemas.signup_email, db:Session):
    user = db.query(models.User).filter(models.User.user_id == user_id).first()
    user.email = request.email
    user.mobile = request.mobile
    # db.add(user_created)
    db.commit()
    db.refresh(user) 
    return  user

def signup_password(user_id: str, request:schemas.signup_password, db:Session):
    user = db.query(models.User).filter(models.User.user_id == user_id).first()
    user.password = hashing.get_password_hash(request.password),
    # db.add(user_created)
    db.commit()
    db.refresh(user) 
    return  user

def signup_profileGender(user_id: str, request:schemas.signup_profileGender, db:Session):
    user = db.query(models.User).filter(models.User.user_id == user_id).first()
    user.gender = request.gender
    # db.add(user_created)
    db.commit()
    db.refresh(user) 
    return  user