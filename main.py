class Employee:
    def __init__(self, name, hourly_rate):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours = 0
        self.bonus = 0

    def work(self, hours):
        self.hours += hours

    def add_bonus(self, bonus):
        self.bonus += bonus

    def salary(self):
        return self.hours * self.hourly_rate + self.bonus

    def info(self):
        return f"{self.name} | Soat: {self.hours} | Maosh: {self.salary()}"


class Payroll:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def show(self):
        for i, e in enumerate(self.employees):
            print(i, e.info())


pay = Payroll()

while True:
    print("\n1.Xodim 2.Soat 3.Bonus 4.Hisobot 0.Exit")
    c = input(">>> ")

    if c == "1":
        pay.add_employee(Employee(input("Ism: "), int(input("Soat narxi: "))))
    elif c == "2":
        pay.employees[int(input("Index: "))].work(int(input("Soat: ")))
    elif c == "3":
        pay.employees[int(input("Index: "))].add_bonus(int(input("Bonus: ")))
    elif c == "4":
        pay.show()
    elif c == "0":
        break
