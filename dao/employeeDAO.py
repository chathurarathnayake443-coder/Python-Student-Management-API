from sqlalchemy.orm import Session
from model.employee_data import EmployeeData

class employeeDAO:
    def __init__(self, db:Session):
        self.db = db

    # Save Data
    def saveData(self, employee:EmployeeData) -> EmployeeData:
        self.db.add(employee)
        self.db.commit()
        self.db.refresh(employee)
        return employee

    # Find By ID
    def find_by_id(self, emp_id:int) -> EmployeeData | None:
        return self.db.get(EmployeeData, emp_id)

    # Update
    def update(self, employee:EmployeeData) -> EmployeeData:
        self.db.commit()
        self.db.refresh(employee)
        return employee

    # Delete
    def delete(self, employee:EmployeeData) -> None:
        self.db.delete(employee)
        self.db.commit()


