from fastapi import FastAPI
from Application.get_system_status import get_system_status

app = FastAPI()

@app.get("/sys_status")
def show_system_status():
    try:
        status = get_system_status()
        return status
    except ValueError as e:
        return e
