from datetime import datetime, timedelta

class Talk:
    def __init__(self, title, start_time, duration):
        self.title = title
        self.start_time = start_time
        self.end_time = start_time + timedelta(minutes=duration)
        self.duration = duration
    
    def overlaps_with(self, other):
        return not (self.end_time <= other.start_time or self.start_time >= other.end_time)
    
    def __str__(self):
        return f"{self.title}: {self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')}"

class Conference:
    def __init__(self, name):
        self.name = name
        self.talks = []
    
    def add_talk(self, title, start_time_str, duration):
        start_time = datetime.strptime(start_time_str, "%H:%M")
        new_talk = Talk(title, start_time, duration)
        
        for talk in self.talks:
            if new_talk.overlaps_with(talk):
                print(f"Ошибка: Доклад «{title}» пересекается с докладом «{talk.title}»")
                return False
        
        self.talks.append(new_talk)
        self.talks.sort(key=lambda t: t.start_time)
        print(f"Доклад «{title}» добавлен")
        return True
    
    def total_duration(self):
        total = sum(talk.duration for talk in self.talks)
        print(f"Суммарное время докладов: {total} минут")
        return total
    
    def longest_break(self):
        if len(self.talks) < 2:
            print("Недостаточно докладов для вычисления перерыва")
            return 0
        
        max_break = 0
        for i in range(len(self.talks) - 1):
            break_duration = (self.talks[i+1].start_time - self.talks[i].end_time).total_seconds() / 60
            if break_duration > max_break:
                max_break = break_duration
        
        print(f"Самый продолжительный перерыв: {max_break} минут")
        return max_break
    
    def print_schedule(self):
        print(f"\nРасписание конференции «{self.name}»:")
        for talk in self.talks:
            print(f"  {talk}")

conf = Conference("Python Conf 2026")

while True:
    print("\n1. Добавить доклад")
    print("2. Показать расписание")
    print("3. Суммарное время")
    print("4. Самый продолжительный перерыв")
    print("5. Выйти")
    
    choice = input("Выберите действие: ")
    
    if choice == "1":
        title = input("Название доклада: ")
        start = input("Время начала (ЧЧ:ММ): ")
        duration = int(input("Длительность (минуты): "))
        conf.add_talk(title, start, duration)
    elif choice == "2":
        conf.print_schedule()
    elif choice == "3":
        conf.total_duration()
    elif choice == "4":
        conf.longest_break()
    elif choice == "5":
        break