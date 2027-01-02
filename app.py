import uvicorn
from fastapi import FastAPI, Form, HTTPException, File, UploadFile
from analyzer import analyze_text, top_words, letter_counter

app = FastAPI()

MAX_FILE_SIZE = 1_000_000

def build_result(text: str) -> dict:
    words = analyze_text(text)
    return {
        "10 Самых частых слов: ": top_words(words),
        "Значимых слов": sum(words.values()),
        "Уникальных": len(words),
        "Букв": letter_counter(text),
    }

@app.post("/paste-text")
async def pastetext(text: str = Form(...)):
    return build_result(text)

@app.post("/analyze-file")
async def analyze_file(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".txt"):
        raise HTTPException(status_code=400, detail="Получен файл не в формате .txt")

    raw = await file.read(MAX_FILE_SIZE + 1)
    if len(raw) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="Файл слишком большой")
    if not raw.strip():
        raise HTTPException(status_code=422, detail="Файл пустой")

    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="Файл должен быть в кодировке UTF-8")

    return build_result(text)

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)