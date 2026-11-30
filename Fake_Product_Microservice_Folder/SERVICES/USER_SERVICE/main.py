rom fastapi import FastAPI

from api.router import api_router

app = FastAPI(
    title="FAKE PRODUCT DETECTER - USER SERVICE",
    version="1.0.0"
)

app.include_router(
    api_router,
    prefix="/api"
)

@app.get("/")
def root():
    
    return{
        "message":"user service is running"
    }
