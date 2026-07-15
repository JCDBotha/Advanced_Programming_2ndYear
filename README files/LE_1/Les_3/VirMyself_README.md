🔄 The Flow in Plain Steps
App starts

You run:

powershell
python -m uvicorn main:app --reload
Uvicorn is the server. It kicks everything off and loads your main.py.

main.py initializes

Inside main.py, you create your app:

python
app = FastAPI()
→ This is your main application object.

Then you call:

python
skep_tabel()
→ This is a function from db.py that makes sure your users table exists in SQLite.

Client sends a request

Example: POST /users with a name + email.

Uvicorn receives the request and passes it to FastAPI.

FastAPI processes the request

**FastAPI looks at your route (@app.post("/users")).**

Pydantic checks if the data is **valid** (name long enough, email correct).

If valid → FastAPI calls kry_verbinding() from db.py to open the database.

SQLite does the work

The SQL command runs (INSERT, SELECT, UPDATE, DELETE).

Data is stored or retrieved from the database file.

Response goes back

FastAPI closes the database connection.

It sends a JSON response back to the client.

Uvicorn delivers that response over the network.