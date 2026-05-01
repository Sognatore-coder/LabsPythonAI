import csv

def print_school_results(school, class_num):
    with open("rez.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        participants = []
        for row in reader:
            login = row["login"]
            parts = login.split('-')
            if len(parts) >= 4 and parts[2] == school and parts[3] == class_num:
                name_parts = row["user_name"].strip('"').split()
                if len(name_parts) >= 3:
                    surname = name_parts[-2]  # предпоследняя часть — фамилия
                    score = int(row["Score"])
                    participants.append((surname, score))
    
    participants.sort(key=lambda x: (-x[1], -ord(x[0][0] if x[0] else '')))
   
    for surname, score in participants:
        print(f"{surname} {score}")

print_school_results("36", "11")