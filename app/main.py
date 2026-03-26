from fastapi import FastAPI
from app.routers import compliance

app = FastAPI()

app.include_router(compliance.router, prefix="/compliance", tags=["Compliance"])

@app.get("/")
async def root():
    return {"status": "VeriHome System Online"}
