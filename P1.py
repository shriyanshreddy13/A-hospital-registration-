name = input("What is your name?")
age = input("How old are you?")
gender = input("What is your gender?")
patient_type = input('have you checked in with us before [y/n]?').strip().lower()
if patient_type == "y":
    print(f"welcome back {name} who is {age} {gender}.")
elif patient_type == "n":
    print(f"hello! {name} and you are {age} {gender}?")
else :
    print("answer me properly")
health = int(input("how are you feeling on a scale of 1 to 10: ")) 
if health >= 5:
    print("please wait in the waiting room.")
elif health < 5:
    print("go straight and left to the emergency room. ")
else health >10 :
    print("please enter a number between 1 and 10")
