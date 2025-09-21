from fastapi import APIRouter, UploadFile, File
from fastapi.responses import Response
import PyPDF2
from gtts import gTTS
import tempfile

router = APIRouter()

@router.post("/read_pdf/")
async def read_pdf(pdf: UploadFile = File(...)):
    reader = PyPDF2.PdfReader(pdf.file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    if not text.strip():
        return {"error": "No readable text found in PDF"}

    tts = gTTS(text=text, lang="en")
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tts.save(temp_file.name)

    with open(temp_file.name, "rb") as f:
        audio_bytes = f.read()

    return Response(content=audio_bytes, media_type="audio/mpeg")
