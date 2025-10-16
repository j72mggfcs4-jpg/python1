class Employee:
    def __init__(self, first_name, last_name, position, region, base_salary=0):
        self.first_name = first_name
        self.last_name = last_name
        self.position = position
        self.region = region
    def calculate_salary(self):
        salary = self.base_salary
        if self.region == 'Москва':
            salary *= 1.2
        elif self.region == 'Санкт-Петербург':
            salary *= 1.1
        else:
            pass
        return salary
    def __repr__(self):
        return f"{self.first_name} {self.last_name}, {self.position}"

class Manager(Employee):
    def __init__(self, first_name, last_name, region, sales_performance_percentage, plan_target=100):
        super().__init__(first_name, last_name, 'менеджер', region)
        self.sales_performance_percentage = sales_performance_percentage
        self.plan_target = plan_target
        self.base_salary = 100000
    def calculate_bonus(self):
        bonus_percentage = min(max((self.sales_performance_percentage / self.plan_target) * 20, 5), 20)
        if self.sales_performance_percentage > 100:
            bonus_percentage *= 2
        return self.base_salary * (bonus_percentage / 100)
    def calculate_salary(self):
        fixed_salary = super().calculate_salary()
        total_salary = fixed_salary + self.calculate_bonus()
        return total_salary

class Developer(Employee):
    def __init__(self, first_name, last_name, region, hourly_rate, hours_worked):
        super().__init__(first_name, last_name, 'разработчики', region)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked
        self.base_salary = 0

    def calculate_salary(self):
        salary = self.hourly_rate * self.hours_worked
        if self.region == 'Москва':
            salary *= 1.2
        elif self.region == 'Санкт-Петербург':
            salary *= 1.1
        return salary

class Marketer(Employee):
    def __init__(self, first_name, last_name, region, project_budgets):
        super().__init__(first_name, last_name, 'маркетолог', region)
        self.project_budgets = project_budgets
        self.base_salary = 80000

    def calculate_project_bonuses(self):
        total_bonus = sum(budget * 0.01 for budget in self.project_budgets)
        return total_bonus

    def calculate_salary(self):
        fixed_salary = super().calculate_salary()
        total_salary = fixed_salary + self.calculate_project_bonuses()
        return total_salary


if __name__ == "__main__":

    manager_moscow = Manager('Иван', 'матвеев', 'Москва', 120)
    print(manager_moscow, ":зарплата =", round(manager_moscow.calculate_salary()))

    marketer_spb = Marketer('Анна', 'Семёнова', 'Санкт-Петербург', [1000000])
    print(marketer_spb, ": Зарплата =", round(marketer_spb.calculate_salary()))

    developer_temporary = Developer('Сергей', 'андреев', 'Краснодар', 1000, 160)
    print(developer_temporary, ": зарплата =", round(developer_temporary.calculate_salary()))
