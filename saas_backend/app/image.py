# app/main.py
from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import JSONResponse
from PIL import Image, ImageFilter
import io
import base64

router = APIRouter()

@router.post("/edit_image/")
async def edit_image(
    file: UploadFile = File(...),
    action: str = Form(...),        # resize, sharpen, grayscale, rotate
    width: int = Form(None),
    height: int = Form(None),
    rotate: int = Form(None),       # rotation degrees
    format: str = Form("PNG")       # target format
):
    try:
        img = Image.open(file.file)

        # Apply edits
        if action == "resize" and width and height:
            img = img.resize((width, height))
        elif action == "sharpen":
            img = img.filter(ImageFilter.SHARPEN)
        elif action == "grayscale":
            img = img.convert("L")
        elif action == "rotate" and rotate:
            img = img.rotate(rotate, expand=True)

        # Save to buffer
        buf = io.BytesIO()
        img.save(buf, format=format.upper())
        buf.seek(0)

        # Encode to base64 for frontend preview
        img_base64 = base64.b64encode(buf.read()).decode("utf-8")
        return JSONResponse({
            "image": f"data:image/{format.lower()};base64,{img_base64}"
        })
    except Exception as e:
        return {"error": str(e)}
