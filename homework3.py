class Employees:
    def __init__(self, name, skill):
        self.name = name
        self.skill_list = [skill]


    def add_skill(self, skill):
        self.skill_list.append(skill)

    def list_skill(self):
        print(f'All the skills in the team:{self.skill_list}')


class Manager(Employees):
    def __init__(self, name, skill, employee_list):
        super().__init__(name, skill, employee_list[name])
        self.employee_list = employee_list
        print(employee_list)

    def add_team_member(self, employee_list):
        self.name.append(employee_list)


class Director(Manager):
    def __init__(self, name, skill, employee_list, departments):
        super().__init__(name, skill, employee_list, departments)
        print()

emp_pelle = Employees('Pelle', 'Python')
emp_lollo = Employees('Lollo', 'Excel')
emp_pelle.add_skill('OOP')

emp_lollo.list_skill()
emp_pelle.list_skill()