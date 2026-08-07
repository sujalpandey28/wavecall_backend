from pydantic import BaseModel

class Refresh_Token(BaseModel):
    refresh_token: str

class TokenData(BaseModel):
    user_id: str
    mobile: str
    role: str
    scope: str
    iss: str
    tenant_id: str

class Create_User(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    gender: str
    mobile: str
    password: str

class Login_User(BaseModel):
    username : str
    password : str

class signup_name(BaseModel):
    first_name: str
    last_name: str
    username: str

class signup_email(BaseModel):
    email: str
    mobile: str

class signup_password(BaseModel):
    password: str

class signup_profileGender(BaseModel):
    gender: str
    # profile_picture: str

class UserResponse(BaseModel):
    user_id: str
    first_name: str
    last_name: str
    username: str
    is_active: bool

    class Config:
        from_attributes = True

class CallRequest(BaseModel):
    receiver_id: str
    first_name: str
    last_name: str
    call_type: str

class AcceptCall(BaseModel):
    request_id : str
    caller_id: str
    

class RejectCall(BaseModel):
    request_id: str
    caller_id:str

class EndedCall(BaseModel):
    request_id: str
    receiver_id: str
