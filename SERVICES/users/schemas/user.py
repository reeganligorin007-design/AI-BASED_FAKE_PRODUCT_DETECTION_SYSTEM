from pydantic import BaseModel,EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    
    username : str
    email : EmailStr
    password : str
    role_id : int
    account_status : "active"
    
class UserLogin(BaseModel):
    
    email : EmailStr
    password : str
    
class UserUpdate(BaseModel): 
    
    username   : Optional[str] = None
    email : Optional[EmailStr] = None
    role_id: Optional[int] = None
    account_status: Optional[str] = None
    
class UserResponse(BaseModel):
    
    user_id : int
    username : str
    email : EmailStr
    role_id : int
    account_status : str
    created_at : Optional[datetime]
    updated_at : Optional[datetime]
    
class token(BaseModel):
    
    access_token : str
    token_type : str

    
