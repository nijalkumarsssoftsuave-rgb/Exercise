from repository.UserRepo import UserRepository
from schemas.user import UserCreate,UserOutput,userInLogin,UserwithToken
from Security.authHelper import AuthHelper
from Security.hashHElper import hashingHelp
from sqlalchemy.orm import Session
from fastapi import HTTPException

class UserService:
    def __init__(self,session:Session):
        self.__userRepository = UserRepository(session= session)

    def signup(self, user_details:UserCreate) -> UserOutput:
        if self.__userRepository.user_exist_by_email(email=user_details.email):
            raise HTTPException(status_code=400,detail="Please Login")
        
        hashed_passowrd = hashingHelp.hash_password(plain_password=user_details.password)
        user_details.password = hashed_passowrd
        return self.__userRepository.create_data(user_data=user_details)
    
    def login(self,login_data:userInLogin)-> UserwithToken:
        if not self.__userRepository.user_exist_by_email(email=login_data.email):
            raise HTTPException(status_code=    400,detail="Please create an account")
        
        user = self.__userRepository.get_user_by_email(email=login_data.email)
        if hashingHelp.verify_password(plain_password=login_data.password,hashed_password=user.password):
            token = AuthHelper.sign_jwt(user_id=user.id)
            if token:
                return UserwithToken(token=token)
            raise HTTPException(status_code=500,detail="Invalid token")
        raise HTTPException(status_code=400, detail="Password mismatch")

     