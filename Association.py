class Project:
    def __init__(self, title):
        self.title = title
class Employee:
    def __init__(self, name):
        self.name = name
    def work_on(self, project):
        print(self.name,"is working on",project.title)
p1 = Project("The weather Forcast")
p2 = Project("Library System")
e1 = Employee("Chaitra")
e1.work_on(p1)
e1.work_on(p2)
