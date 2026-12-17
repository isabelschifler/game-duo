"""Ecos de Eldoria: servidor.

Entrega os arquivos do jogo (pasta public/) e cuida das salas online via Socket.IO.
Para rodar:  python main.py
"""
import os
from pathlib import Path

import socketio
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from server.sockets import sio

BASE_DIR = Path(__file__).parent

api = FastAPI(title="Ecos de Eldoria")


@api.get("/health")
async def health():
    return {"status": "ok"}


# O site fica na raiz ("/"). Esta linha precisa vir depois das rotas acima.
api.mount("/", StaticFiles(directory=BASE_DIR / "public", html=True), name="public")

# Junta o site (FastAPI) com o canal em tempo real (Socket.IO) num só servidor.
app = socketio.ASGIApp(sio, other_asgi_app=api)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=int(os.environ.get("PORT", 3000)))
