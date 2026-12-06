import gc
from importlib import import_module

team = import_module("1.team")
Employee, Manager = team.Employee, team.Manager


def test_constructor_and_inheritance():
    tasks = {"Audit": "New"}
    manager = Manager("Ana", 7500, tasks, "QA", "E66_Barbieru")
    assert isinstance(manager, Employee)
    assert (manager.name, manager.salary, manager.position, manager.department) == (
        "Ana", 7500, "QA", "E66_Barbieru")
    manager.modify_task("Audit", "Done")
    assert tasks == {"Audit": "New"}


def test_counters_and_lifetime():
    gc.collect()
    before = Employee.emp_count
    created = Manager.mgr_count
    employees, managers = team.create_team()
    assert employees[0].emp_count == managers[0].emp_count == before + 2
    assert Manager.mgr_count == created + 1
    del employees, managers
    gc.collect()
    assert Employee.emp_count == before
    assert Manager.mgr_count == created + 1


def test_tasks_salary_and_filter(capsys):
    a, b = Employee("Alin", 5000), Employee("Ana", 5200)
    a.modify_task("Inventar")
    a.modify_task("Raport", "Done")
    assert a.tasks == {"Inventar": "New", "Raport": "Done"}
    assert b.tasks == {}
    a.display_task("Done")
    assert capsys.readouterr().out.splitlines() == ["Taskuri cu statusul Done", "Raport"]
    a.update_salary(5500)
    assert a.salary == 5500


def test_individual_variant(capsys):
    employees, managers = team.create_team()
    assert len(managers) == 1 and len(managers[0].tasks) == 1
    managers[0].display_employee()
    assert capsys.readouterr().out == "Team Lead\n"
    employees[0].display_employee()
    assert capsys.readouterr().out == "Nume: Alin, salariu: 5000\n"
    employees[0].display_emp_count()
    assert str(employees[0].emp_count) in capsys.readouterr().out
