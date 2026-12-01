def is_valid_command(command):
    if ((command != "0") and (command != "1") and (command != "2") and (command != "exit")):
        return False
    elif command == "exit":
        print("Полёт прерван")
        exit()
    else: return True

def can_burn(power, fuel):
    if ((fuel - power) < 0):
        return False
    else: return True

def simulate_step(height, speed, fuel, power, gravity, thrust_step):   
    speed = speed + gravity - thrust_step * power if (speed + gravity - thrust_step * power > 0) else 0
    fuel -= power
    height = height - speed if (height - speed) > 0 else 0
    return (height, speed, fuel)

def get_status(height, speed, safe_speed=2):
    if(height > 0):
        return "В полёте"
    elif((height == 0) & (speed <= safe_speed)):
        return "Посадка успешна"
    elif((height == 0) & (speed > safe_speed)):
        return "Авария"

def format_state(height, speed, fuel):
    return f"Высота: {height} | Скорость: {speed} | Топливо: {fuel}"

def main():
    height = 24
    speed = 3
    fuel = 8
    gravity = 2
    thrust_step = 3
    print(format_state(height, speed, fuel))
    while True:
        power = input()
        if not is_valid_command(power):
            print("Ошибка команды")
        elif not can_burn(int(power), fuel):
            print("Недостаточно топлива")
        else:
            power = int(power)
            height, speed, fuel = simulate_step(height, speed, fuel, power, gravity, thrust_step)
            print(format_state(height, speed, fuel))
            if (get_status(height, speed) == "Посадка успешна") or (get_status(height, speed) == "Авария"):
                print(get_status(height, speed))
                break
                
main()
