from database import engine,Base
from model.user import User

def create_tables():
    Base.metadata.create_all(bind = engine)

    