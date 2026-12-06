import random

def dice_experiment():

    dice = random.randint(1, 6)

    print("you reolled some thing got",dice)

    if dice % 2 == 0:
        print(" u got a even number")
    else:
        print("u got a odd number")

        if dice == 6:
            print("congratulations you got the highest number")

dice_experiment()

