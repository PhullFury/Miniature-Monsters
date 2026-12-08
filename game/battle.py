from enum import Enum
import random

class Type(Enum):
    Grass = 1
    Water = 2
    Fire = 3


class Mon:
    def __init__(self, name="mon", monType=Type.Grass, power=1, hpmax=1):
        self.name = name 
        self.monType = monType
        self.power = power
        self.hpmax = hpmax
        self.hp = hpmax

    def __str__(self):
        return f"{self.name}. Type:{self.monType}, Power:{self.power} and HP: {self.hp}/{self.hpmax}"

    def damage(self):
        self.hp -= 1
        if (self.hp < 0):
            self.hp = 0

    def heal(self):
        self.hp += 1
        if (self.hp > self.hpmax):
            self.hp = self.hpmax

    def gainpower(self, gain):
        self.power += gain

class Tutor():
    def __init__(self, name="tutor", mon=Mon(), heals=0):
        self.name = name
        self.mon = mon
        self.heals = heals

    def __str__(self):
        return f"{self.name} has {self.mon.name} and {self.heals} heals"

    def healMon(self):
        if (self.heals > 0):
            self.mon.heal()
            self.heals -= 1


def fight(mon1, mon2):
    combined = mon1.power + mon2.power
    mon1adv = False
    if (mon1.monType == Type.Fire and mon2.monType == Type.Grass):
        combined += mon1.power
        mon1adv = True
    elif (mon1.monType == Type.Grass and mon2.monType == Type.Fire):
        combined += mon2.power
    elif (mon1.monType.value < mon2.monType.value):
        combined += mon1.power
        mon1adv = True
    elif (mon1.monType.value > mon2.monType.value):
        combined += mon2.power

    randnum = random.randint(1, combined)

    didmon1win = False
    if (mon1adv):
        if (randnum <= mon1.power*2):
            mon2.damage()
            didmon1win = True
        else:
            mon1.damage()
    else:
        if (randnum <= mon1.power):
            mon2.damage()
            didmon1win = True
        else:
            mon1.damage()

    return didmon1win
    #print(f"The random number:{randnum}, the range: 1 - {combined}")


def fightMenu(tutor, mon):
    option = 0
    
    print(f"You are fighting {mon.name}")
    while (option != 4):
        print("1. Fight")
        print("2. Heal")
        print("3. Assess")
        print("4. Run")
        option = input("Your option: ").strip()

        if (option == "1"):
            results = fight(tutor.mon, mon)
            if (results):
                print("Your mon won!")
            else:
                print("Your mon lost...")
        elif (option == "2"):
            if (tutor.mon.hp >= tutor.mon.hpmax):
                print(f"{tutor.mon.name} already at max hp")
            else:
                if (tutor.heals > 0):
                    tutor.healMon()
                    print(f"Healed {tutor.mon.name}")
                else:
                    print("You are out of heals...")            
        elif (option == "3"):
            print(tutor.mon)
            print(mon)
            print(f"Number of heals:{tutor.heals}")
        elif (option == "4"):
            break
        else:
            print("Please pick a valid option!")
        print()

        if (tutor.mon.hp == 0):
            print("You lost the fight...")
            option = 4
        elif (mon.hp == 0):
            print("You won the fight...")
            tutor.mon.gainpower(mon.power // 2)
            option = 4

def getRandoMon(Mon):
    number = int(len((Mon)))
    randnum = random.randrange(0, number)
    return Mon[randnum]

def main():
    mon1 = Mon("mon1", Type.Fire, 3, 3)
    mon2 = Mon("mon2", Type.Grass, 3, 3)
    mon3 = Mon("mon3", Type.Water, 3, 3)
    mon4 = Mon("mon4", Type.Fire, 3, 3)
    mon5 = Mon("mon5", Type.Grass, 3, 3)
    mon6 = Mon("mon6", Type.Water, 3, 3)
    tutor = Tutor("tutor", mon1, 2)
    randomMonList = [mon2, mon3, mon4, mon5, mon6]


    print("Stats before battle")
    print(tutor.mon)
    print(f"Heals {tutor.heals}")
    print()
    fightMenu(tutor, getRandoMon(randomMonList))
    print("Stats after battle")
    print(tutor.mon)
    print(tutor.heals)
    '''
    while (mon1.hp > 0 and mon2.hp > 0):
        fight(mon1, mon2)
        print(mon1)
        print(mon2)
    if (mon1.hp > mon2.hp):
        print("mon1 wins")
    else:
        print("mon2 wins")
    '''

if __name__ == "__main__":
    main()