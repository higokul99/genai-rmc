# main.py
import uvicorn
from api.v1.main import app

if __name__ == "__main__":
    print("Select user type: 1.Employee 2.Project Manager 3.Management")
    choice = input("Enter option: ")
    if choice == "1":
        emp_id = int(input("Enter Employee ID: "))
        print("Options: 1. Career Guidance 2. New Project")
        action_choice = input("Enter choice: ")
        action = "career_guidance" if action_choice == "1" else "new_project"
        import requests
        # Simplified direct call
        from api.v1.employees import employee_options
        print(employee_options(emp_id, action))
    elif choice == "2":
        emp_id = int(input("Enter Employee ID: "))
        job_id = int(input("Enter Job ID: "))
        from api.v1.projects import match_employee
        print(match_employee(emp_id, job_id))
    else:
        print("Option 3 TBD")

    uvicorn.run(app, host="0.0.0.0", port=8000)
