class Employee:
    """Clasa de baza pentru angajati."""

    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}
        Employee.emp_count += 1
        self._counted = True

    def __del__(self):
        if getattr(self, "_counted", False):
            Employee.emp_count -= 1
            self._counted = False

    def display_emp_count(self):
        print(f"Total angajați: {Employee.emp_count}")

    def display_employee(self):
        print(f"Nume: {self.name}, salariu: {self.salary}")

    def update_salary(self, new_salary):
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name, current in self.tasks.items():
            if current == status:
                print(name)