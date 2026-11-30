from fastapi import APIRouter

from api.endpoint import user

api_router = APIRouter()

api_router.include_router(user.router,prefix="/users",tags=["Users"])

