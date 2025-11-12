from abc import ABC, abstractmethod
from typing import List

class OrganizationComponent(ABC):
    """
    Абстрактный базовый класс для всех компонентов организации (и для
    отдельных сотрудников, и для целых отделов).
    """
    def __init__(self, name: str):
        self.name = name

    def add(self, component: 'OrganizationComponent'):
        pass  # По умолчанию компоненты не могут иметь дочерних элементов

    def remove(self, component: 'OrganizationComponent'):
        pass

    @abstractmethod
    def display(self, level: int = 0):
        """Отображение структуры компонента."""
        pass

    @abstractmethod
    def get_budget(self) -> float:
        """Получение бюджета, необходимого для компонента."""
        pass

    @abstractmethod
    def get_employee_count(self) -> int:
        """Получение общего числа сотрудников."""
        pass

    def find_employee(self, name: str) -> 'OrganizationComponent':
        """Поиск сотрудника по имени."""
        if self.name == name and isinstance(self, (Employee, Contractor)):
            return self
        return None

    def list_all_employees(self) -> List['OrganizationComponent']:
        """Возвращает список всех сотрудников."""
        if isinstance(self, (Employee, Contractor)):
            return [self]
        return []


class Employee(OrganizationComponent):
    """Класс для представления отдельного сотрудника."""
    def __init__(self, name: str, position: str, salary: float):
        super().__init__(name)
        self.position = position
        self.salary = salary

    def display(self, level: int = 0):
        indent = "  " * level
        print(f"{indent}- {self.name} ({self.position}) - Зарплата: ${self.salary:,.2f}")

    def get_budget(self) -> float:
        return self.salary

    def get_employee_count(self) -> int:
        return 1

    def set_salary(self, new_salary: float):
        """Изменение зарплаты сотрудника."""
        print(f"Зарплата сотрудника {self.name} изменена с ${self.salary:,.2f} на ${new_salary:,.2f}")
        self.salary = new_salary


class Contractor(OrganizationComponent):
    """Класс для представления контрактора (временного сотрудника)."""
    def __init__(self, name: str, project: str, payment: float):
        super().__init__(name)
        self.project = project
        self.payment = payment

    def display(self, level: int = 0):
        indent = "  " * level
        print(f"{indent}- {self.name} (Контрактор, проект: '{self.project}') - Оплата: ${self.payment:,.2f}")

    def get_budget(self) -> float:
        # Зарплата контрактора не включается в бюджет отдела
        return 0.0

    def get_employee_count(self) -> int:        return 0



class Department(OrganizationComponent):
    """
    Класс для представления отдела, который может содержать
    как сотрудников, так и другие подотделы.
    """
    def __init__(self, name: str):
        super().__init__(name)
        self._children: List[OrganizationComponent] = []

    def add(self, component: OrganizationComponent):
        self._children.append(component)

    def remove(self, component: OrganizationComponent):
        self._children.remove(component)

    def display(self, level: int = 0):
        indent = "  " * level
        print(f"{indent}+ {self.name} (Отдел)")
        for child in self._children:
            child.display(level + 1)

    def get_budget(self) -> float:
        total_budget = 0
        for child in self._children:
            total_budget += child.get_budget()
        return total_budget

    def get_employee_count(self) -> int:
        total_employees = 0
        for child in self._children:
            total_employees += child.get_employee_count()
        return total_employees

    def find_employee(self, name: str) -> OrganizationComponent:
        """Рекурсивный поиск сотрудника в отделе и подотделах."""
        for child in self._children:
            found = child.find_employee(name)
            if found:
                return found
        return None

    def list_all_employees(self) -> List[OrganizationComponent]:
        """Возвращает плоский список всех сотрудников в отделе и подотделах."""
        employee_list = []
        for child in self._children:
            employee_list.extend(child.list_all_employees())
        return employee_list



if __name__ == "__main__":
    print("\n" + "="*40)
    print("Демонстрация работы паттерна 'Компоновщик'")
    print("="*40)

    ceo = Employee("Иван Иванов", "CEO", 150000)
    cto = Employee("Петр Петров", "CTO", 120000)
    dev1 = Employee("Анна Сидорова", "Разработчик Python", 80000)
    dev2 = Employee("Сергей Кузнецов", "Разработчик Java", 85000)
    qa1 = Employee("Елена Смирнова", "Тестировщик", 60000)
    marketing_manager = Employee("Ольга Морозова", "Маркетолог", 75000)
    contractor = Contractor("Алексей Новиков", "Дизайн логотипа", 5000)

    company = Department("ООО 'Технологии'")
    tech_department = Department("Технический департамент")
    development_team = Department("Команда разработки")
    qa_team = Department("Команда тестирования")
    marketing_department = Department("Отдел маркетинга")

    company.add(ceo)
    company.add(tech_department)
    company.add(marketing_department)

    tech_department.add(cto)
    tech_department.add(development_team)
    tech_department.add(qa_team)

    development_team.add(dev1)
    development_team.add(dev2)
    qa_team.add(qa1)

    marketing_department.add(marketing_manager)
    marketing_department.add(contractor) # Добавляем контрактора


    print("\n--- Структура организации ---")
    company.display()

    print("\n--- Расчет бюджета и штата ---")
    print(f"Общий бюджет компании: ${company.get_budget():,.2f}")
    print(f"Общий штат компании: {company.get_employee_count()} сотрудников")
    print(f"Бюджет технического департамента: ${tech_department.get_budget():,.2f}")
    print(f"Штат технического департамента: {tech_department.get_employee_count()} сотрудников")

    print("\n--- Дополнительные задания ---")

    print("\n1. Изменение зарплаты:")
    dev1.set_salary(90000)
    print(f"Новый бюджет технического департамента: ${tech_department.get_budget():,.2f}")

    print("\n2. Поиск сотрудника:")
    employee_to_find = "Елена Смирнова"
    found = company.find_employee(employee_to_find)
    if found:
        print(f"Сотрудник '{employee_to_find}' найден:")
        found.display()
    else:
        print(f"Сотрудник '{employee_to_find}' не найден.")

    print("\n4. Список всех сотрудников в Техническом департаменте:")
    tech_employees = tech_department.list_all_employees()
    for emp in tech_employees:
        print(f" - {emp.name} ({emp.position})")