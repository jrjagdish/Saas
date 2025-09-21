from pydantic import BaseModel,HttpUrl

class URLrequest(BaseModel):
    url:HttpUrl

class URLresponse(BaseModel):
    original_url: str
    short_url: str 

class Event(BaseModel):
    date: str  
    time: str  
    note: str    
