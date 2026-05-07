class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_name(self):
        return self.name

    def get_salary(self):
        return self.salary

    def set_salary(self, new_salary):
        self.salary = new_salary

# Misol:
employee = Employee("Ali", 5000)
print(employee.get_name())  # Ali
print(employee.get_salary())  # 5000
employee.set_salary(6000)
print(employee.get_salary())  # 6000
