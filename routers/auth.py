from fastapi import APIRouter,Depends
from schemas.user import UserCreate,userInLogin,UserwithToken,UserOutput
from sqlalchemy.orm import Session 
from service.userService import UserService
from database import get_db
authRouter = APIRouter()


@authRouter.post("/login",status_code=200,response_model=UserwithToken)
def login(loginDetails: userInLogin , session:Session = Depends(get_db)):
    try:
        return UserService(session=session).login(login_data=loginDetails)
    except Exception as error:
        print(error)
        raise error

@authRouter.post("/signup",status_code=201,response_model=UserOutput) 
def signup(signupDeatils: UserCreate,session:Session = Depends(get_db)):
    try:
        return UserService(session=session).signup(user_details=signupDeatils)
    except Exception as error:
        print(error)
        raise error