# --- Importeer nodige modules / Import required modules ---
from fastapi import FastAPI, HTTPException   # FastAPI bou die web API; HTTPException hanteer foutboodskappe (bv. 404)
from pydantic import BaseModel, EmailStr, Field  # Pydantic valideer data (BaseModel = basis vir model, EmailStr = e-pos veld, Field = ekstra reëls)
from db import kry_verbinding, skep_tabel  # Importeer funksies uit db.py om met die databasis te werk

# --- Skep 'n FastAPI instansie / Create a FastAPI instance ---
app = FastAPI()   # Hierdie is jou hooftoepassing wat Uvicorn sal laat loop - klas 

# --- Skep tabel wanneer die app begin / Create table when app starts ---
skep_tabel()   # Maak seker die 'users' tabel bestaan in die SQLite databasis
# Hierdie is 'n funksie, nie 'n klas nie

# --- Definieer 'n Pydantic-model vir validering / Define a Pydantic model for validation ---
class Gebruiker(BaseModel):   # 'Gebruiker' beskryf hoe 'n gebruiker se data moet lyk
    name: str = Field(min_length=3)   # 'name' moet minstens 3 karakters lank wees
    email: EmailStr   # 'email' moet 'n geldige e-posadres wees

# --- Root endpoint / route ---
@app.get("/")   # Hierdie roete hanteer versoeke na die hoofadres (http://127.0.0.1:8000/)
def lees_root():
    return {"boodskap": "Welkom by Les 3 SQLite FastAPI projek!"}   # Stuur 'n eenvoudige boodskap terug as JSON

# --- CREATE: Voeg nuwe gebruiker by / Add new user ---
@app.post("/users", status_code=201)   # 'POST' roete vir nuwe gebruiker; 201 = suksesvol geskep
def skep_gebruiker(gebruiker: Gebruiker):   # Ontvang 'n gebruiker se data en valideer dit teen die Gebruiker-model
    verbinding = kry_verbinding()   # Maak 'n verbinding met die SQLite databasis
    kursor = verbinding.execute(    # Voer 'n SQL INSERT opdrag uit om die data te stoor
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (gebruiker.name, gebruiker.email)
    )
    verbinding.commit()   # Stoor die verandering permanent in die databasis
    nuwe_id = kursor.lastrowid   # Kry die ID van die nuwe gebruiker
    verbinding.close()   # Sluit die databasisverbinding
    return {"id": nuwe_id, **gebruiker.dict()}   # Stuur die nuwe gebruiker se data terug as JSON

# --- READ: Kry alle gebruikers / Retrieve all users ---
@app.get("/users")   # 'GET' roete om alle gebruikers te lees
def kry_gebruikers():
    verbinding = kry_verbinding()   # Maak 'n verbinding met die databasis
    rye = verbinding.execute("SELECT * FROM users").fetchall()   # Haal alle rye uit die 'users' tabel
    verbinding.close()   # Sluit die verbinding
    return [dict(ry) for ry in rye]   # Skakel elke ry na 'n dictionary en stuur as 'n lys van JSON-objekte

# --- UPDATE: Werk bestaande gebruiker op / Update existing user ---
@app.put("/users/{gebruiker_id}")   # 'PUT' roete om 'n spesifieke gebruiker op te dateer
def werk_gebruiker_op(gebruiker_id: int, gebruiker: Gebruiker):   # Ontvang die gebruiker se ID en nuwe data
    verbinding = kry_verbinding()   # Maak 'n verbinding met die databasis
    kursor = verbinding.execute(    # Voer 'n SQL UPDATE opdrag uit
        "UPDATE users SET name = ?, email = ? WHERE id = ?",
        (gebruiker.name, gebruiker.email, gebruiker_id)
    )
    verbinding.commit()   # Stoor die verandering
    geraak = kursor.rowcount   # Kyk hoeveel rye geraak is (0 = niks verander)
    verbinding.close()   # Sluit die verbinding

    if geraak == 0:   # As geen gebruiker gevind is nie
        raise HTTPException(status_code=404, detail="Gebruiker nie gevind nie")   # Stuur 'n 404 fout terug

    return {"id": gebruiker_id, **gebruiker.dict()}   # Stuur die opgedateerde gebruiker se data terug

# --- DELETE: Verwyder gebruiker / Delete user ---
@app.delete("/users/{gebruiker_id}")   # 'DELETE' roete om 'n spesifieke gebruiker te verwyder
def verwyder_gebruiker(gebruiker_id: int):   # Ontvang die gebruiker se ID
    verbinding = kry_verbinding()   # Maak 'n verbinding met die databasis
    kursor = verbinding.execute("DELETE FROM users WHERE id = ?", (gebruiker_id,))   # Voer 'n SQL DELETE opdrag uit
    verbinding.commit()   # Stoor die verandering
    geraak = kursor.rowcount   # Kyk of 'n ry verwyder is
    verbinding.close()   # Sluit die verbinding

    if geraak == 0:   # As geen gebruiker gevind is nie
        raise HTTPException(status_code=404, detail="Gebruiker nie gevind nie")   # Stuur 'n 404 fout terug

    return {"boodskap": "Gebruiker suksesvol verwyder"}   # Bevestig dat die gebruiker verwyder is
