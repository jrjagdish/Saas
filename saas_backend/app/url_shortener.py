from fastapi import APIRouter,HTTPException
from app.schemas import URLrequest,URLresponse
import pyshorteners
from app.supabase_client import supabase




router = APIRouter()

@router.post('/url_shortener',response_model=URLresponse)
async def shorten_url(req:URLrequest):
    try:
        s= pyshorteners.Shortener(timeout=10)
        short_url = s.tinyurl.short(str(req.url))
        supabase.table('urls').insert({
            "original_url": str(req.url),
            "short_url": short_url
        }).execute()

        return {"original_url": str(req.url), "short_url": short_url}

    except Exception as e:
       raise HTTPException(status_code=500, detail=str(e))    
