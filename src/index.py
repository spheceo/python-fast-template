from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/favicon.ico")
def favicon():
    return FileResponse("public/favicon.ico")

@app.get("/")
def index():
    return {
        "message": "Welcome to {{ project_name }}!"
    }
