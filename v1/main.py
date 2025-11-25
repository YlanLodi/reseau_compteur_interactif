from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

# Création de l'instance FastAPI
app = FastAPI()

# Variable pour stocker la valeur du compteur
compteur = 0

# --- 1. D'abord, on déclare les routes de l'API ---
# FastAPI les vérifiera en priorité.

@app.get("/get_value")
async def get_value():
    global compteur
    return {"count": compteur}

@app.post("/add")
async def add():
    global compteur
    compteur += 1
    return {"count": compteur}

@app.post("/sub")
async def sub():
    global compteur
    compteur -= 1
    return {"count": compteur}


# --- 2. Enfin, on monte le service de fichiers statiques ---
# Cette route "catch-all" (fourre-tout) ne sera utilisée que si
# aucune des routes API ci-dessus n'a correspondu.
app.mount("/", StaticFiles(directory="static", html=True), name="static")