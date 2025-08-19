import re


class Guruh:
    def __init__(self,nomi):
        self.nomi=nomi
        self.g_baza=[]   # Bu yerda guruh va guruhlardagi oquvchilar royhati saqlanadi
    def info(self):
        return self.nomi

class User:
    def __init__(self,name,surname,phone,login,parol):
        self.name=name
        self.surname=surname
        self.phone=phone
        self.login=login
        self.parol=parol
        self.u_baza=[]   #malumotlar saqlanadi

    def add_user(self):
        ss=input("\n1. Teacherlar qo'shish \n2. Studentlar qo'shish: ")
        if ss=="1":
            while True:
                n = input("Name: ")
                n1 = r"^[A-Z][a-z]{0,14}$"
                if re.match(n1, n):
                    name = n
                    break
                else:
                    print("***** name noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            while True:
                s = input("Surname: ")
                s1 = r"^[A-Z][a-z]{0,20}$"
                if re.match(s1, s):
                    surname = s
                    break
                else:
                    print("***** surname noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            while True:
                p = input("Phone: ")
                p1 = r"^\+998\s\d{2}\s\d{3}\s\d{2}\s\d{2}$"
                if re.match(p1, p):
                    phone = p
                    break
                else:
                    print("***** telefon raqamingiz noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            while True:
                l = input("Login: ")
                l1 = r"^\d{5}$"
                if re.match(l1, l):
                    login = l
                    break
                else:
                    print("***** loginingiz noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            while True:
                pa = input("Parol: ")
                pa1 = r"^\d{5}$"
                if re.match(pa1, pa):
                    parol = pa
                    break
                else:
                    print("***** parolingiz noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            print("        \n*****Teacher muvaffaqiyatli qo'shildi*****")
            t = User(name, surname, phone, login, parol)
            t.u_baza.append(t)
        elif ss=="2":
            while True:
                n = input("Name: ")
                n1 = r"^[A-Z][a-z]{0,14}$"
                if re.match(n1, n):
                    name = n
                    break
                else:
                    print("***** name noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            while True:
                s = input("Surname: ")
                s1 = r"^[A-Z][a-z]{0,20}$"
                if re.match(s1, s):
                    surname = s
                    break
                else:
                    print("***** surname noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            while True:
                p = input("Phone: ")
                p1 = r"^\+998\s\d{2}\s\d{3}\s\d{2}\s\d{2}$"
                if re.match(p1, p):
                    phone = p
                    break
                else:
                    print("***** telefon raqamingiz noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            while True:
                l = input("Login: ")
                l1 = r"^\d{4}$"
                if re.match(l1, l):
                    login = l
                    break
                else:
                    print("***** loginingiz noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            while True:
                pa = input("Parol: ")
                pa1 = r"^\d{4}$"
                if re.match(pa1, pa):
                    parol = pa
                    break
                else:
                    print("***** parolingiz noto'g'ri kiritildi, iltimos qaytadan kiriting *****")
            print("        \n*****Student muvaffaqiyatli qo'shildi*****")
            t = User(name, surname, phone, login, parol)
            t.u_baza.append(t)

    def user_korish(self):
        xx=input("\n1. Teacherlar ro'yhati \n2. Studentlar ro'yhati: ")
        if xx=="1":
            for i in self.u_baza:
                ab=r"^\d{5}$"
                if re.match(i.login,ab):
                    print(f"Name: {i.name}")
                    print(f"Surname: {i.surname}")
        elif xx=="2":
            for i in self.u_baza:
                b = r"^\d{4}$"
                if re.match(i.login,b):
                    print(f"Name: {i.name}")
                    print(f"Surname: {i.surname}")

    def add_gurpa(self):
        nomi=input("guruh nomi: ")
        guruh=Guruh(nomi)
        self.u_baza.append(guruh)


a=User("ali","valiy","+998901234567","123123","321321")
