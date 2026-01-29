import os
import platform
import psutil
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any

app = FastAPI(
    title="InfraMonitor API",
    description="API de monitoramento para demonstração de conhecimentos em Cloud/DevOps",
    version="1.0.0"
)

ENV = os.getenv("ENVIRONMENT", "development")

@app.get("/")
async def root():
    return {
        "status": "online",
        "environment": ENV,
        "message": "API rodando em container Docker pronta para Coolify/Railway"
    }

@app.get("/health")
async def get_health_metrics() -> Dict[str, Any]:

    try:
        metrics = {
            "os": platform.system(),
            "cpu_usage_percent": psutil.cpu_percent(interval=1),
            "memory_usage_percent": psutil.virtual_memory().percent,
            "disk_usage_percent": psutil.disk_usage('/').percent,
        }
        return {
            "node_status": "healthy",
            "metrics": metrics,
            "logs_enabled": True if ENV == "development" else False
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao coletar métricas: {str(e)}")

@app.get("/config")
async def get_app_config():

    return {
        "app_name": os.getenv("APP_NAME", "Default Monitor"),
        "port": os.getenv("PORT", "8000"),
        "python_version": platform.python_version()
    }
