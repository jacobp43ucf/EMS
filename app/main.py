from fastapi import FastAPI

app = FastAPI()

@app.get("/health") # is health check endpoint or API
def health_check():
    return {"status": "ok"}