from fastapi import FastAPI
from pydantic import BaseModel
from src.generate import generate_doc

app = FastAPI()

class CodeInput(BaseModel):
    code: str

@app.post("/generate-doc")
def generate(input: CodeInput):
    result = generate_doc(input.code)
    return {"documentation": result}