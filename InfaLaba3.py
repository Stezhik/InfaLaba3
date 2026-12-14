class MooreMachine:
    def __init__(self): #метод выполняется при создании объекта
        self.state="Закрыт"
    def get_output(self):
        if self.state=="Закрыт":
            return "Блокировать проход"
        elif self.state=="Открыт":
            return "Разрешить проход"
        elif self.state=="Ошибка":
            return "Сигнал ошибки"

    def process(self,event):
        if self.state=="Закрыт":
            if event=="card":
                self.state="Открыт"
            elif event=="push":
                self.state="Ошибка"

        elif self.state=="Открыт":
            if event=="push" or event=="pass":
                self.state="Закрыт"

        elif self.state=="Ошибка":
            if event=="reset":
                self.state="Закрыт"


class MealyMachine:
    def __init__(self):
        self.state="Закрыт"

    def process(self,vvod):
        if self.state=="Закрыт":
            if vvod=="card":
                self.state="Открыт"
                return "Разрешить проход"
            elif vvod=="push":
                self.state="Ошибка"
                return "Сигнал ошибки"
            elif vvod=="pass":
                return "Блокировать проход"
            elif vvod=="reset":
                return "Турникет уже закрыт"

        elif self.state=="Открыт":
            if vvod=="card":
                return "Проход уже разрешен"
            elif vvod=="push":
                self.state="Закрыт"
                return "Закрыть турникет"
            elif vvod=="pass":
                self.state="Закрыт"
                return "Закрыть турникет"
            elif vvod=="reset":
                return "Сброс не требуется. Турникет остается открытым."

        elif self.state=="Ошибка":
            if vvod=="reset":
                self.state="Закрыт"
                return "Сброс ошибки"
            else:
                return "Турникет заблокирован,ошибка"

import time
events=["push", "reset", "card", "pass"]*2500

moore=MooreMachine()
start=time.perf_counter()
for event in events:
    moore.process(event)
    out=moore.get_output()
mooreTime =time.perf_counter()-start

mealy=MealyMachine()
start=time.perf_counter()
for event in events:
    out=mealy.process(event)
mealyTime=time.perf_counter()-start

print("Время работы автомата Мура: ", mooreTime)
print("Время работы автомата Мили: ", mealyTime)



def markov(text,rules):
    while True:
        change=False
        
        for old, new, final in rules:
            if old in text:
                text=text.replace(old,new,1)
                print("Промежуточный результат:", text)
                if final:
                    print("Было применено заключительное правило")
                    return text
                change=True
                break
        if not change:
            print("Больше нет подходящих правил")
            break
    return text


rules = [
    # Турникет закрыт
    ("Закрыт|card", "@card1", False),
    ("@card1", "Открыт|Карта принята. Турникет открылся.", True),

    ("Закрыт|push", "@push1", False),
    ("@push1", "Ошибка|Попытка пройти без карты. Турникет заблокирован.", True),

    ("Закрыт|pass", "@pass1", False),
    ("@pass1", "Закрыт|Проход запрещен. Турникет закрыт.", True),

    ("Закрыт|reset", "@reset1", False),
    ("@reset1", "Закрыт|Турникет уже находится в обычном состоянии.", True),

    # Турникет открыт
    ("Открыт|card", "@card2", False),
    ("@card2", "Открыт|Карта уже принята. Турникет остается открытым.", True),

    ("Открыт|push", "@push2", False),
    ("@push2", "Закрыт|Створка толкнута. Турникет закрылся.", True),

    ("Открыт|pass", "@pass2", False),
    ("@pass2", "Закрыт|Человек прошел. Турникет закрылся.", True),

    ("Открыт|reset", "@reset2", False),
    ("@reset2", "Открыт|Сброс не требуется. Турникет остается открытым.", True),

    # Турникет в состоянии ошибки
    ("Ошибка|card", "@card3", False),
    ("@card3", "Ошибка|Турникет заблокирован. Сначала сбросьте ошибку.", True),

    ("Ошибка|push", "@push3", False),
    ("@push3", "Ошибка|Турникет заблокирован. Сначала сбросьте ошибку.", True),

    ("Ошибка|pass", "@pass3", False),
    ("@pass3", "Ошибка|Турникет заблокирован. Сначала сбросьте ошибку.", True),

    ("Ошибка|reset", "@reset3", False),
    ("@reset3", "Закрыт|Ошибка сброшена. Турникет снова закрыт.", True)
]



while True:
    print("\nВыберите исходную строку:")
    print("1-турникет: закрыт")
    print("2-турникет: открыт")
    print("3-турникет: ошибка")
    print("0-выход")
    choice=input("ваш выбор: ")
    if choice=="0":
        print("Выход из программы")
        break
    elif choice=="1":
        sost="Закрыт"
    elif choice=="2":
        sost="Открыт"
    elif choice=="3":
        sost="Ошибка"
    else:
        print("Неверный выбор, еще раз")
        continue

    print("\nВыберите действие:")
    print("1-Приложить карту")
    print("2-Толкнуть турникет")
    print("3-Пройти")
    print("4-Сбросить ошибку")

    deistv = input("Ваш выбор: ")
    if deistv == "1":
        deistv = "card"
    elif deistv == "2":
        deistv = "push"
    elif deistv == "3":
        deistv = "pass"
    elif deistv == "4":
        deistv = "reset"
    else: 
        print("Неверный выбор, еще раз")
        continue
    
    stText=sost+"|"+deistv


    result=markov(stText,rules)
    print("Исходная строка:", stText)
    print("Результат:", result)