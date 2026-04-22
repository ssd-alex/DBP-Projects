from fastapi import FastAPI

app = FastAPI(title="Ecosistema Digital UNMSM")

@app.get("/", tags=["Inicio"])
async def read_root():
    return {
        "status": "success", 
        "plataforma": "UNMSM-FISI",
        "message": "Bienvenido al Ecosistema"
    }

@app.get("/health", tags=["Mantenimiento"])
async def health_check():
    return {"check": "Servicios Cloud operativos", "status": "online"}
