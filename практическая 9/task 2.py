is_counting = False
people_between = 0

participant_name = input("Введите имя участника: ")

while participant_name != "Левон":
    if is_counting:
        people_between += 1
    if participant_name == "Александра":
        is_counting = True
    participant_name = input("Введите имя участника: ")
else:
    print(f"Количество людей между Александрой и Левоном: {people_between}")
