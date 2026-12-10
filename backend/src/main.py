from fastapi import FastAPI

app = FastAPI(title="Backend Landing")


@app.get("/")
async def health_check():
    return {"status":"ok"}