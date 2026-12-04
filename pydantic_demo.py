from pydantic import BaseModel
 
class User(BaseModel):
    name : str
    age : int
    location : str
    """
    {
        "name" : "swathi",
        "age" : 22,
        "location" : "chennai"
    }
    """
u = User(name = "swathi", age = 22, location = "chennai")
print(u.model_dump())