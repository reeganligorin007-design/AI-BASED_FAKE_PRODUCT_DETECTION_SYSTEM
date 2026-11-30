from sqlalchemy import Column,String,Boolean,Integer,TIMESTAMP
from sqlalchemy.sql import func
from core.database import base

class User(base):
    __tablename__="users"
    user_id=Column(Integer,primary_key=True,index=True)
    username=Column(String(100),nullable=False)
    email=Column(String(150),unique=True,nullable=False,index=True)
    password_hash=Column(String(250),nullable=False)
    role_id = Column(Integer(20))
    account_status = Column(String(20))
    created_at=Column(TIMESTAMP,server_default=func.current_timestamp())
    updated_at=Column(TIMESTAMP,server_default=func.current_timestamp())
    
    
    
    
