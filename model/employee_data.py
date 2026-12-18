from sqlalchemy import Column, Integer, String
from dao.database import Base

class EmployeeData (Base):
    __tablename__ = "employee_table"

    # The Structure of the Table
    employee_id: Column(Integer(primary_key=True, index=True))
    full_name: Column(String(100), nullable=False)
    email: Column(String(100), unique=True)
    age: Column(Integer,nullable=False)
    course: Column(String(255), nullable=False)
