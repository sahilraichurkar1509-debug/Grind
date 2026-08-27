from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path

from .routers.tasks import router as tasks_router

app = FastAPI()
app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_methods=["*"],
	allow_headers=["*"],
)
app.include_router(tasks_router)


@app.get("/")
def frontend():
	return FileResponse(Path(__file__).resolve().parent.parent / "grind.html")


@app.get("/health")
def health_check():
	return {"status": "ok"}
