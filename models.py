from pydantic import BaseModel,Field,ConfigDict


class CreateBook(BaseModel):
    title:str = Field(pattern=r'\S') 
    author:str = Field(pattern=r'\S') 
    price :float = Field(ge=0)
    stock : int = Field(ge = 0)
    category : str = Field(pattern=r'\S') 
    
    
    
class UpdateBook(BaseModel):
    id : int = Field(gt=0)
    title:str = Field(pattern=r'\S') 
    author:str = Field(pattern=r'\S') 
    price :float = Field(ge=0)
    stock : int = Field(ge = 0)
    category : str = Field(pattern=r'\S') 
