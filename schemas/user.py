from pydantic import EmailStr,BaseModel
from typing import Union

class UserCreate(BaseModel):
    first_name:str
    last_name:str
    email:EmailStr
    password:str

class UserOutput(BaseModel):
    id:int
    first_name:str
    last_name:str
    email:EmailStr
    model_config = {
        "from_attributes": True
    }

class userUpdate(BaseModel):
    id:int
    first_name :Union[str,None] = None
    last_name:Union[str,None] = None
    email:Union[EmailStr,None] = None
    password:Union[str,None] = None

class userInLogin(BaseModel):
    email:EmailStr
    password:str

class UserwithToken(BaseModel):
    token:str

