import random 
def pick_a_ball():
    balls = ['red', 'blue', 'green', 'yellow', 'orange']
    result = random.choice(balls)
    pro = balls.count('red') / len(balls)
    print("probability of picking a red ball:", pro)

    if result == 'red':
        return "You picked a red ball!"
    else:
        return'better luck next time!'

result = pick_a_ball()
print(result)