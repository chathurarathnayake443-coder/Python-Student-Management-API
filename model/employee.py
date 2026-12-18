from pydantic import BaseModel

class employee_dto(BaseModel):
    emp_id:int
    name:str
    department:str
    country:str
    salary:float