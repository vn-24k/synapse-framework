from fastapi import FastAPI
from core.workflow import manager
from memory.vector_db import memory
from core.config import settings

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

@app.get("/")
def read_root():
    return {"status": "online", "system": settings.PROJECT_NAME}

@app.get("/history")
def get_history():
    # Puxa os últimos pensamentos dos agentes da memória SQLite
    history = memory.retrieve_recent(limit=20)
    return [{"agent": h[0], "content": h[1]} for h in history]

@app.post("/task")
async def create_task(idea: str):
    # Roda o fluxo multi-agente via API
    result = await manager.run_collaboration(idea)
    return result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
