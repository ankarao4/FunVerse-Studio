from typing import Literal
from pydantic import BaseModel,Field
ProjectType=Literal["General","3D Animation","Video","VFX","Audio","2D Animation"]
class ProjectCreate(BaseModel):
    name:str=Field(min_length=1,max_length=80)
    project_type:ProjectType="General"
    description:str=Field(default="",max_length=500)
class ProjectRead(BaseModel):
    id:str
    name:str
    project_type:str
    description:str
    created_at:str
    updated_at:str
