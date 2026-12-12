from pydantic import BaseModel, ConfigDict

class TodoBase(BaseModel):
    title : str
    description : str
    completed : bool = False

class TodoCreate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id: int

    model_config = ConfigDict(from_attributes=True)