#1st training based on a mechanic on Dragon Ball Legends game

import time

def indestructibleDBL():
    indestructible_active = False
    indestructible_expiry = 0
    artCardCost_count = 0 # Counter to stack the duration of artCardCost debuff
    stack_expiry = 0  # This is the "deadline" for artCardCost duration
    base_artCardCost = 20

    print("Press 1 to activate Indestructible and press 0 to stop the Indestructible Simulation")

    while True:
        user_input = input("\nAction : ")
        timer_count = time.time()

        if user_input == "0":
            print("Indestructible Stopped")
            break
        if user_input == "1":
            if not indestructible_active:
                indestructible_active = True # activate the indestructible state
                indestructible_expiry = timer_count + 30 # last for 30 seconds
                print("Indestructible will be active for 30 seconds!")
            
            # Check Indestructible Duration
            if timer_count > indestructible_expiry:
                indestructible_active = False
                print("Indestructible expired!")
            # Now go to "stacking debuff", if user click 1 in between the 5 seconds duration
            if timer_count<= stack_expiry:
                artCardCost_count += 1
            else:
                artCardCost_count = 1

            stack_expiry = timer_count + 5 # duration of artCardCost availability , once it reaches 5 seconds, the stack will reset to +5 instead of +10, +15, etc
            added_cost = artCardCost_count * 5 # how many times user click 1 in between the 5 seconds duration, the art card cost will increase by +5
            total_cost = base_artCardCost + added_cost

            print(f"OUTPUT: Total Arts Card Cost {total_cost} (+{added_cost})")
        
        else:
            print("Invalid Input, please select only 1 or 0")

indestructibleDBL()