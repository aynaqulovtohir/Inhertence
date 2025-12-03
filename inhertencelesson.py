from pprint import pprint
class Person:
    def __init__(self,name,date_tugilgan,country):
        self.ismi=name
        self.yoshi=2025-date_tugilgan
        self.mamlakat=country


person1=Person("Tohir",1995,"O'zbekiston")
print(person1.ismi)
print(person1.yoshi)
pprint(person1.mamlakat)

class Jasur(Person):
    def __init__(self, name, age, country,kasbi):
        super().__init__(name, age, country)
        self.Kasbi=kasbi
print("______________________")
jasur=Jasur("Jasur",2005,"Tajikistan","O'qituvchi")
print(jasur.ismi)
print(jasur.yoshi)
print(jasur.mamlakat)
print(jasur.Kasbi)

class Hamid(Jasur):
    def __init__(self, name, age, country, kasbi,mashinasi):
        super().__init__(name, age, country, kasbi)
        self.Mashina=mashinasi
print("______________________")
hamid=Hamid("Hamid",2001,"Gretsiya","Shafiyor","BMW")
print(hamid.ismi)
print(hamid.yoshi)
print(hamid.mamlakat)
print(hamid.Kasbi)
print(hamid.Mashina)
        