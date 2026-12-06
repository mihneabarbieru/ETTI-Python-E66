from config import DEPARTMENT, Y
from .employee import Employee


class Manager(Employee):
    """Manager cu poziție, departament și un contor al managerilor creați."""

    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks.update(task)
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        print(self.position)


def create_team():
    employees = [Employee("Alin", 5000)]
    managers = []
    for number in range(1, Y // 5 + 1):
        tasks = {f"Verificare raport {i}": "New" for i in range(1, Y // 6 + 1)}
        manager = Manager(f"Manager {number}", 7500, tasks, "Team Lead", DEPARTMENT)
        managers.append(manager)
    return employees, managers


def main():
    employees, managers = create_team()
    for person in employees + managers:
        person.display_employee()
    print("Employee.emp_count (prin instanță):", employees[0].emp_count)
    print("Manager.emp_count (prin instanță):", managers[0].emp_count)
    print("Manageri creați:", Manager.mgr_count)
    for manager in managers:
        manager.display_task("New")


if __name__ == "__main__":
    main()
