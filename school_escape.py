import time 
MAX_HEALTH=100

def show_status(health):
    percent=health/MAX_HEALTH*100
    print("Health:",health,"("+str(int(percent)) + "%)")
    
def get_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("That's not a number. Try again.")
            continue 

def progress_bar(message):
    print(message)
    for i in range(1,6):
        print(i*20, "%")

def classroom():
    print("Room 1: The classroom ")
    print("The whiteboard says: (8*3)/(2*3)")
    answer=(8*3)/(2*3)
    guess=get_number("Your answer: ")
    if guess == answer:
        print("A desk drawer opens. You find a key!")
        return True
    else:
        print("Wrong! The principal found you!")
        return False 


def cafeteria(has_key):
    print("Room 2: The Cafeteria")
    if has_key:
        print("You unlock the door into the cafeteria")
        print("A note on the table says.......")
        print("What has hands but can't clap??")
        guess= input("Your answer: ")
        if guess=="clock" or guess=="a clock":
            print("Correct! The door slowly opens")
            return True 
        else: 
            print("Wrong! The angry lunch lady chases you")
            return False 
    else:
        print("The door is locked you need a key!")
        return False 


def front_office(health):
    print("Room 3: The Front Office")
    print("The exit keypad needs a code. ")
    print("A sticky note says: code=100+25/5")
    code=100+25/5
    guess= get_number("Enter the code: ")
    if guess != code: 
        print("Wrong code. The janitor finds you")
        return False
    return True 



def print_heart():
    print()
    print("   *****       *****")
    print("  *******     *******")
    print(" *********   *********")
    print("*********** ***********")
    print("***********************")
    print(" *********************")
    print("  *******************")
    print("   *****************")
    print("    ***************")
    print("     *************")
    print("      ***********")
    print("       *********")
    print("        *******")
    print("         *****")
    print("          ***")
    print("           *")
    print()


def main():
    health=MAX_HEALTH
    room=1
    has_key=False
    escaped=False
    print("You are locked in a school.")
    print("Solve 3 rooms to escape before you run out of health.")
    
    while health>0 and not escaped:
        show_status(health)
        
        if room==1:
            has_key=classroom()
            if has_key:
                room=2
            else:
                health=health-20
        elif room==2:
            if cafeteria(has_key):
                room=3
            else:
                health=health-15
        else:
            if front_office(health):
                count = 1
                while count <= 3:
                    print("Unlocking" + "." * count)
                    time.sleep(1)
                    count = count + 1
                print("The door is OPEN!")
                progress_bar("Unlocking the doors")
                escaped=True
            else: 
                health=health-25
    if escaped:
        print("You escaped!!!!")
        print_heart()
    else:
        print("You ran out of health. GAME OVER")
main()
