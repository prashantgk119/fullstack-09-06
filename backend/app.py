from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import create_engine, text
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

engine = create_engine(
    "mysql+pymysql://root:root@host.docker.internal:3307/contactdb"
)

class Contact(BaseModel):
    name: str
    email: str

@app.post("/contact")
def add_contact(contact: Contact):
    with engine.connect() as conn:
        conn.execute(
            text(
                "INSERT INTO contacts(name,email) VALUES(:name,:email)"
            ),
            {
                "name": contact.name,
                "email": contact.email
            }
        )
        conn.commit()

    return {"message": "Saved"}

@app.get("/contacts")
def get_contacts():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM contacts"))

        return [
            {
                "id": row[0],
                "name": row[1],
                "email": row[2]
            }
            for row in result
        ]