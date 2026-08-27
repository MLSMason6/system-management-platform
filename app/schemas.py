from pydantic import BaseModel


class SystemCreate(BaseModel):
    name: str 
    environment: str 
    status: str 
    owner: str 
    version: str 


class SystemResponse(SystemCreate):
    id: int 

    model_config = {"from_attributes": True}