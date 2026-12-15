from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API", version="0.1.0")


class NoteIn(BaseModel):
    text: str = Field(min_length=1, max_length=500)


class Note(NoteIn):
    id: int


notes: dict[int, Note] = {}
next_id = 1


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/notes", response_model=Note, status_code=201)
def create_note(payload: NoteIn):
    global next_id
    note = Note(id=next_id, text=payload.text)
    notes[next_id] = note
    next_id += 1
    return note


@app.get("/notes", response_model=list[Note])
def list_notes():
    return list(notes.values())


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    del notes[note_id]