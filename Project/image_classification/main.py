from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Tea(BaseModel):
    id: int
    name: str
    age: float

teas: List[Tea] = []

@app.get("/")
def read_root():
    return {"Greetings!":"Welcome to programming world."}

@app.post("/teas")
def get_teas():
    return teas

@app.post("/teas")
def add_teas(tea: Tea):
    teas.append(tea)
    return tea

@app.put("/teas/{teas_id}")
def update_teas(tea_id: int, updated_tea: Tea):
    for index, tea in enumerate(teas):
        if tea.id == tea.id:
            teas[index]  = updated_tea
            return updated_tea
    return {"Error":f"{tea_id} not found."}

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            deleted = teas.pop(index)
            return deleted
    return {"error": "Tea not found."}





# Upload image
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse



@app.post("/upload/")
async def upload_image(file: UploadFile = File(...)):
    contents = await file.read()
    with open(f"uploaded_{file.filename}", "wb") as f:
        f.write(contents)
    return {"filename": file.filename}

@app.get("/")
def main():
    content = """
    <form action="/upload/" enctype="multipart/form-data" method="post">
    <input name="file" type="file">
    <input type="submit">
    </form>
    """
    return HTMLResponse(content=content)