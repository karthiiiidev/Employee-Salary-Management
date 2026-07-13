from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    @abstractmethod
    def calculate_salary(self):

        pass

    def display_payroll_info(self):

        print(f"ID: {self.employee_id} | Name: {self.name} | Monthly Salary: ${self.calculate_salary():,.2f}")




class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, annual_salary):
        super().__init__(name, employee_id)
        self.annual_salary = annual_salary

    def calculate_salary(self):

        return self.annual_salary / 12


class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id, hourly_rate, hours_worked_per_week):
        super().__init__(name, employee_id)
        self.hourly_rate = hourly_rate
        self.hours_worked_per_week = hours_worked_per_week

    def calculate_salary(self):

        return self.hourly_rate * self.hours_worked_per_week * 4.33


class Freelancer(Employee):
    def __init__(self, name, employee_id, project_rate, projects_completed):
        super().__init__(name, employee_id)
        self.project_rate = project_rate
        self.projects_completed = projects_completed

    def calculate_salary(self):

        return self.project_rate * self.projects_completed



if __name__ == "__main__":

    payroll = [
        FullTimeEmployee("Sneha", "FT001", 84000),           
        PartTimeEmployee("Franci", "PT002", 25, 20),    
        Freelancer("Deepu", "FL003", 1500, 3)             
        ]

    print(" Welcome to the Employee Salary Management System ")

    while True:
        print("\n=== Main Menu ===")
        print("1. View Current Payroll Report (Polymorphism Demo)")
        print("2. Add a New Employee")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            print("\n--- Current Month Payroll ---")
            for emp in payroll:
                
                emp.display_payroll_info()
            print("-----------------------------\n")

        elif choice == "2":
            name = input("Enter employee name: ").strip()
            emp_id = input("Enter unique employee ID: ").strip()
            
            print("\nSelect Employee Type:")
            print("1. Full-Time")
            print("2. Part-Time")
            print("3. Freelancer")
            emp_type = input("Choice (1-3): ").strip()

            try:
                if emp_type == "1":
                    annual = float(input("Enter Annual Base Salary: $"))
                    payroll.append(FullTimeEmployee(name, emp_id, annual))
                    print(f" Full-Time Employee '{name}' added successfully!")
                
                elif emp_type == "2":
                    rate = float(input("Enter Hourly Rate: $"))
                    hours = float(input("Enter Weekly Hours: "))
                    payroll.append(PartTimeEmployee(name, emp_id, rate, hours))
                    print(f" Part-Time Employee '{name}' added successfully!")
                
                elif emp_type == "3":
                    rate = float(input("Enter Per-Project Rate: $"))
                    projects = int(input("Enter Number of Projects Completed This Month: "))
                    payroll.append(Freelancer(name, emp_id, rate, projects))
                    print(f" Freelancer '{name}' added successfully!")
                
                else:
                    print(" Invalid employee type selection.")
            except ValueError:
                print(" Invalid numerical entry. Employee registration aborted.")

        elif choice == "3":
            print("\nExiting system. Have a great day!")
            break
        else:
            print(" Invalid choice. Please pick 1, 2, or 3.")