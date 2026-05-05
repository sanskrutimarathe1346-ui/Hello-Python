class stud:
    def get(self):
        self.name=input("enter name=")
        self.year=input("enter year=")
class info(stud):
    def display(self):
        print(self.name)
        print(self.year)
obj=info()
obj.get()
obj.display()
