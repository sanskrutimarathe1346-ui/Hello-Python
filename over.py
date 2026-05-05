
class Animal:
    def breathe(self):
        print("oxygen")
    def feed(self):
        print("feed() animal")
class herbi(Animal):
    def feed(self):
        print("feed() herbi")

h1=herbi()
h1.feed()
h1.breathe()
        
