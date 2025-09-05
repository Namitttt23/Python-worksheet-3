# 1

def difference_from_17(num):
    if num > 17:
        return 2 * abs(num - 17)
    else:
        return abs(num - 17)

n = int(input("Enter the number you want to check: "))
print("Difference from 17:", difference_from_17(n))


# 
def test_range(n):
    if (n >= 100 and n <= 1000) or n == 2000:
        return True
    else:
        return False

n = int(input("Enter the number you want to check if in range 100-1000 or 2000: "))
print("Is in range:", test_range(n))


# 3
def reverse(s):
    return s[::-1]

str_input = input("Enter the string to reverse: ")
print("Reversed string:", reverse(str_input))


# 4
def count_case(s):
    upper = 0
    lower = 0
    for i in s:
        if i.isupper():
            upper += 1
        elif i.islower():
            lower += 1
    return {"uppercase": upper, "lowercase": lower}

str_input = input("Enter the string to count uppercase and lowercase letters: ")
print("Letter counts:", count_case(str_input))


# 5

def distinct_list(lst):
    new_lst = []
    for i in lst:
        if i not in new_lst:
            new_lst.append(i)
    return new_lst

lst_input = input("Enter list elements separated by space (e.g. 1 2 3 1 2): ")
lst = list(map(int, lst_input.strip().split()))
print("List with distinct elements:", distinct_list(lst))


# 6

def even(lst):
    even_list = []
    for i in lst:
        if i % 2 == 0:
            even_list.append(i)
    return even_list

lst_input = input("Enter list elements separated by space to filter even numbers: ")
lst = list(map(int, lst_input.strip().split()))
print("Even numbers in the list:", even(lst))


# 7

def robot():
    def move():
        print("Robot moves forward.")
    move()

robot()


# 8. 




# 9.

def move_robot(x, y, direction):
    if direction == 'up':
        return (x, y + 1)
    elif direction == 'down':
        return (x, y - 1)
    elif direction == 'left':
        return (x - 1, y)
    elif direction == 'right':
        return (x + 1, y)
    else:
        return (x, y)

x = int(input("Enter robot's current x position: "))
y = int(input("Enter robot's current y position: "))
direction = input("Enter direction (up/down/left/right): ")
print("New robot position:", move_robot(x, y, direction))


# 10. 

def classify_temperature(temp):
    if temp < 15:
        return "Cold"
    elif 15 <= temp <= 30:
        return "Moderate"
    else:
        return "Hot"

temp = float(input("Enter temperature to classify: "))
print("Temperature classification:", classify_temperature(temp))


# 11

def is_goal_reached(path):
    x, y = 0, 0
    for move in path:
        if move == 'up':
            y += 1
        elif move == 'down':
            y -= 1
        elif move == 'left':
            x -= 1
        elif move == 'right':
            x += 1
    return (x, y) == (2, 0)

path_input = input("Enter robot moves separated by space (up/down/left/right): ").strip().split()
print("Is goal reached:", is_goal_reached(path_input))


