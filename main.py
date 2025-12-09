def read_file():
    try:
        with open("food_goals.txt", "r", encoding="UTF-8") as food_track_file:
            for line in food_track_file:
                print(line)

    except FileNotFoundError:
        print("Invalid. This file does not exist. Try adding entry first, before displaying available inputs.")
                    
def write_file():
    food_list = []
    header = f"{'Day':<10}{'Time':<8}{'Meal':<20}{'Weight':<6}"
    try:
        with open("food_goals.txt", "r+", encoding="UTF-8") as food_track_file:
            for lines in food_track_file:
                food_list.append(lines.strip())

    except FileNotFoundError:
        with open("food_goals.txt", "w+", encoding="UTF-8") as food_track_file:
            pass

    if not food_list:
        food_list.insert(0, header)
    else:
        if food_list[0].strip() != header:
            food_list.insert(0, header)

    with open("food_goals.txt", "w", encoding="UTF-8") as food_track_file:
        for line in food_list:
            food_track_file.write(f"{line}\n")

def add_entry():
    try:
        with open("food_goals.txt", "r", encoding="UTF-8") as food_track_file:
            first_line = food_track_file.readline()
            header = f"{'Day':<10}{'Time':<8}{'Meal':<20}{'Weight':<6}"
            if first_line.strip() != header:
                write_file()

    except FileNotFoundError:
        write_file()

    days = ["mon", "tue", "wed", "thu","fri", "sat", "sun", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday" ]
    while True:
        day = input("Enter the day: ").strip().title()
        if day.lower() not in days:
            print("Invalid input. Enter a valid name for a day of the week.")
            continue
        break
    # while True:

    while True:
        time = input("Enter the time(HH:MM): ").strip()     
        if len(time) == 5 and time[2] == ":":  
            try:      
                hour = int(time.split(":")[0])
                minutes = int(time.split(":")[1])
            except ValueError:
                print("Invalid input. Please enter numbers for time.")
                continue
            if hour in range(0, 24) and minutes in range(0, 60):
                break
            else:
                print("Invalid input. Enter appropriate number for time in this format HH:MM")
        else:
            print("Invalid time input. Ensure time is valid and written in this format HH:MM.")
            continue


    while True:
        meal = input("Enter your meal: ").strip()
        if meal:
            if any(char.isalpha() for char in meal):
                break
            else:
                print("Invalid input. Meal must contain at least one letter.")
        else:
            print("Invalid input. Do not leave meal empty.")
            
    while True:
        weight = input("Enter your weight: ").strip().lower()
        if "kg" in weight:
            weight = weight.split("kg")[0].strip()
        try:
            user_weight = float(weight)
        except ValueError:
            print("Invalid input. Please enter a number for weight.")
            continue

        if user_weight > 0:
            break
        
        else:
            print("Invalid input. Please enter a positive number")
        

    display_food_list = f"{day:<10}{time:<8}{meal:<20}{weight:<6}"
    with open("food_goals.txt", "a", encoding="UTF-8") as food_track_file:
        food_track_file.write(f"{display_food_list}\n")
    print("Entry added successfully.")


add_entry()