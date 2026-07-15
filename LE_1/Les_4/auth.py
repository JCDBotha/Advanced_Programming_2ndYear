# Hierdie lêer is om al die authentication-logika bymekaar te hou:
# This file is to keep all the authentication logic together:
# Hier stel ek Wagwoord-Hashing en JWT Op
# Here I set up Password Hashing and JWT
# Skep 'n Registrasie-Roete - om 'n nuwe gebruiker te registreer met 'n gehaste wagwoord:
# Create a Registration Route - to register a new user with a hashed password:


from datetime import datetime, timedelta
from passlib.context import CryptContext #vir veilige wagwoord-hashing.
from jose import jwt #om JWT-tokens te skep en te verifieer.

# In 'n regte projek: stoor hierdie sleutel in 'n omgewingsveranderlike, nooit in jou kode nie
GEHEIME_SLEUTEL = "verander-hierdie-na-iets-baie-veiliger"
ALGORITME = "HS256"
TOKEN_VERVAL_MINUTE = 60

wagwoord_konteks = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_wagwoord(wagwoord: str) -> str:
    return wagwoord_konteks.hash(wagwoord)

def verifieer_wagwoord(plein_wagwoord: str, gehaste_wagwoord: str) -> bool:
    return wagwoord_konteks.verify(plein_wagwoord, gehaste_wagwoord)

def skep_token(data: dict) -> str:
    data_om_te_enkodeer = data.copy()
    verval_tyd = datetime.utcnow() + timedelta(minutes=TOKEN_VERVAL_MINUTE)
    data_om_te_enkodeer.update({"exp": verval_tyd})
    return jwt.encode(data_om_te_enkodeer, GEHEIME_SLEUTEL, algorithm=ALGORITME)