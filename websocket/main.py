# main.py
import json
from typing import List
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# --- Configuration CORS ---
origins = ["*"]
app.add_middleware(
    CORSMiddleware, 
    allow_origins=origins, 
    allow_credentials=True, 
    allow_methods=["*"], 
    allow_headers=["*"]
)

# --- Gestion du compteur et des connexions ---
compteur = 0
ws_connections: List[WebSocket] = []
print(ws_connections)

async def broadcast_update():
    """Envoie la valeur actuelle du compteur à tous les clients connectés"""
    json_data = json.dumps({"counterValue": compteur})
    disconnected_connections = []
    
    for connection in ws_connections:
        try:
            await connection.send_text(json_data)
        except Exception as e:
            print(f"Erreur lors de l'envoi à un client: {e}")
            disconnected_connections.append(connection)
    
    # Nettoyer les connexions défectueuses
    for connection in disconnected_connections:
        if connection in ws_connections:
            ws_connections.remove(connection)


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    global compteur

    """Endpoint WebSocket pour les mises à jour en temps réel"""
    await websocket.accept()
    ws_connections.append(websocket)
    print(ws_connections)
    print(f"Nouveau client connecté. Total: {len(ws_connections)}")
    
    # Envoyer la valeur actuelle au nouveau client
    await websocket.send_text(json.dumps({"counterValue": compteur}))
    
    try:
        while True:
            # Attendre les actions du client
            action = await websocket.receive_text()
            print(f"Action reçue: {action} de {websocket.client}")
            
            if action == "add":
                compteur += 1
            elif action == "sub":
                compteur -= 1
            else:
                print(f"Action non reconnue: {action}")
                continue
                
            # Diffuser la nouvelle valeur à tous les clients
            await broadcast_update()
            
    except WebSocketDisconnect:
        print(f"Client déconnecté. Total: {len(ws_connections) - 1}")
    except Exception as e:
        print(f"Erreur avec le client {websocket.client}: {e}")
    finally:
        # Nettoyer la connexion
        if websocket in ws_connections:
            ws_connections.remove(websocket)

# Servir les fichiers statiques
app.mount("/", StaticFiles(directory="static", html=True), name="static")