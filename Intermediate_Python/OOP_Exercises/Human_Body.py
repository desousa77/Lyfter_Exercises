class Head:
    def __init__(self, eyes, ears, nose, mouth):
        self.eyes = eyes
        self.ears = ears
        self.nose = nose
        self.mouth = mouth

class Torso:
    def __init__(self, left_arm, right_arm, left_leg, right_leg):
        self.left_arm = left_arm
        self.right_arm = right_arm
        self.left_leg = left_leg
        self.right_leg = right_leg

class Arm:
    def __init__(self, hand):
        self.hand = hand

class Hand:
    def __init__(self, fingers):
        self.fingers = fingers

class Leg:
    def __init__(self, feet):
        self.feet = feet

class Feet:
    def __init__(self, toes):
        self.toes = toes

class Human:
    def __init__(self):
        self.head = Head(eyes=2, ears=2, nose=1, mouth=1)
        self.torso = Torso(
            left_arm=Arm(hand=Hand(fingers=5)),
            right_arm=Arm(hand=Hand(fingers=4)),
            left_leg=Leg(feet=Feet(toes=5)),
            right_leg=Leg(feet=Feet(toes=4))
            )
        
human = Human()
print()
print("Implement Human Body Composition using OOP")
print()
name = input("Please enter the Human Name: ").upper()
print()

print(
    f"{name} Has: \n"
    f"* {human.head.eyes} Eyes\n"
    f"* {human.head.ears} Ears\n"
    f"* {human.head.nose} Nose\n"
    f"* {human.head.mouth} Mouth\n"
    f"* {human.torso.right_arm.hand.fingers} Fingers on Right Hand\n"
    f"* {human.torso.left_arm.hand.fingers} Fingers on Left Hand\n"
    f"* {human.torso.left_leg.feet.toes} Toes on Left Leg\n"
    f"* {human.torso.right_leg.feet.toes} Toes on Right Leg\n"
    )