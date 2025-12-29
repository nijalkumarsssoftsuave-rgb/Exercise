from .BaseRepo import BaseRepository
from model.user import User
from schemas.user import UserCreate

class UserRepository(BaseRepository):
    def create_data(self, user_data : UserCreate):

        newUser = User(**user_data.model_dump(exclude_none=True))

        self.session.add(instance= newUser)
        self.session.commit()
        self.session.refresh(instance= newUser)

        return newUser
    
    def user_exist_by_email(self,email:str) -> bool:
        user = self.session.query(User).filter_by(email=email).first()
        return bool(user)
    
    def get_user_by_email(self,email:str) -> User:
        user = self.session.query(User).filter_by(email=email).first()
        return user 
    
    def get_user_by_id(self,user_id:int) -> User:
        user = self.session.query(User).filter_by(id = user_id).first()
        return user