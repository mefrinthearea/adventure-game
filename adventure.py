import sys

# GAME INTRODUCTION
print("Greetings, adventurer...")

name = input("What is your name? ")

print(f"It is an honor to meet you, {name}.")

choice = input("Choose your class - Mage (1), Knight (2), Assassin (3): ")

inventory = []
points = 0

if choice == "1":
    print("\nYou chose the Mage! Your strength lies in arcane power and ancient mysteries.")
    inventory = ["Wooden Staff", "3x Fireballs", "Mana Shield", "2x Mana Potions"]

elif choice == "2":
    print("\nYou chose the Knight! A stalwart defender, capable of crushing your enemies.")
    inventory = ["Iron Broadsword", "Steel Tower Shield", "2x Health Potions", "Heavy Iron Armor"]

elif choice == "3":
    print("\nYou chose the Assassin! Silent, swift, and deadly. Your home is the shadows.")
    inventory = ["Dual Daggers", "Smoke Bomb", "Poison Vial", "Thieves' Lockpick"]

else:
    print("\nInvalid choice! Confused and unprepared, you set out as a humble peasant.")
    inventory = ["Wooden Stick", "Ripped Clothes"]

wallet = 50

print(f"\n[{name}'s Character Sheet]")
print(f"Items: {inventory}")
print(f"Gold: {wallet} Doubloons")

# SHOPPING 

print("\n----------------------------------------")
print("You embark on your journey. Seeking warmth and sustenance, you step into a bustling tavern.")
print("----------------------------------------")

# Tavern Loop with strict wallet protection
while True:
    print(f"\nYour current gold: {wallet} Doubloons")
    print("The tavern keeper slides an expanded menu across the counter:")
    print("1. Hearty Steak - 10 Doubloons")
    print("2. Healing Potion - 20 Doubloons")
    print("3. Spiced Ale - 5 Doubloons")
    print("4. Leave the tavern")

    tavern_choice = input("\nWhat would you like to buy? (Enter 1, 2, 3, or 4): ")

    if tavern_choice == "1":
        price = 10
        item_name = "Hearty Steak"
    elif tavern_choice == "2":
        price = 20
        item_name = "Healing Potion"
    elif tavern_choice == "3":
        price = 5
        item_name = "Spiced Ale"
    elif tavern_choice == "4":
        print("\nYou wave goodbye to the tavern keeper and head out into the wider world.")
        break
    else:
        print("Invalid choice, try again.")
        continue # Skips the rest of the loop and starts over

    # A single, centralized check to prevent overspending for any item!
    if wallet >= price:
        wallet -= price
        inventory.append(item_name)
        print(f"Success! You bought a {item_name}.")
    else:
        print(f"You don't have enough gold for that! You need {price} Doubloons, but you only have {wallet}.")


# FIRST QUEST
print("\n----------------------------------------")
print("QUEST 1: The Doors of Truth and Lies")
print("On your way to the goblin's dungeon, your path is blocked by a massive stone wall with two identical doors.")
print('"DOORS IN UNION: ONE OF US TELLS THE ABSOLUTE TRUTH AND THE OTHER ONE ABSOLUTE LIES."')
print("\nDoor 1 speaks: 'The treasure is behind Door 2.'")
print("Door 2 speaks: 'The goblin king lives behind Door 1.'")

riddle_choice = input("\nEnter your choice (1 or 2): ")

if riddle_choice == "1":
    print("\nYou push open Door 1...")
    print("CRASH! A trapdoor opens beneath your feet and drops you into a pit of slime!")
    print("You failed the riddle. You lost. GAME OVER!!!!!")
    print(f"Your final score is {points} and you were left with {wallet} Doubloons")
    sys.exit()

elif riddle_choice == "2":
    print("\nYou push open Door 2...")
    print("The door swings open smoothly, revealing a glowing path deeper into the dungeon and a hidden chest!")
    print("Correct! You solved the riddle and found 20 bonus Doubloons inside the chest.")
    wallet += 20
    points += 20

else:
    print("\nIndecisive, you stand there until a guard patrols by and chases you back. GAME OVER")
    print("You waste a lot of time getting nowhere.")
    print(f"Your final score is {points} and you were left with {wallet} Doubloons")
    sys.exit()


print(f"\n[{name}'s Updated Status]")
print(f"Items: {inventory}")
print(f"Gold: {wallet} Doubloons")

# SECOND QUEST
print("\n----------------------------------------")
print("QUEST 2: The Angry Giant")
print("----------------------------------------")
print("You push deeper into the cave. Suddenly, an 8-foot-tall Giant steps out, blocking your path. He looks furious!")
print("Giant: 'WHO ARE YOU! WHAT DO YOU WANT?!'")

# Set up class-specific actions
if choice == "1":
    print("\nYour options: Throw a fireball (A), Raise Mana Shield (B), Run away (C), Offer an item to appease him (D)")
    action = input("What do you do? (A, B, C, or D): ").upper()

elif choice == "2":
    print("\nYour options: Swing Iron Broadsword (A), Raise Steel Shield (B), Run away (C), Offer an item to appease him (D)")
    action = input("What do you do? (A, B, C, or D): ").upper()

elif choice == "3":
    print("\nYour options: Throw dual daggers (A), Offer poisoned drink (B), Throw smoke bomb (C), Offer an item to appease him (D)")
    action = input("What do you do? (A, B, C, or D): ").upper()

else: # Peasant fallback
    print("\nYour options: Swing wooden stick (A), Cower behind rock (B), Run away (C), Offer an item to appease him (D)")
    action = input("What do you do? (A, B, C, or D): ").upper()

# Evaluate the action
if action == "A":
    print("\nBrilliant move! You attack aggressively and the giant is knocked out cold!")
    points += 50
    print(f"Quest 2 Complete! You gained 50 points. Total Score: {points}")

elif action == "B":
    print("\nCRASH! The giant's sheer brute strength completely overpowers your defense.")
    print("The giant swats you away. GAME OVER!!!!!")
    print(f"Your final score was {points} and your remaining items included {inventory}")
    sys.exit()

elif action == "C":
    print("\nYou try to run, but the giant takes massive strides, catches you instantly, and tosses you out.")
    print("GAME OVER!!!!!")
    print(f"Your final score was {points} and your remaining items included {inventory}")
    sys.exit()

elif action == "D":
    print(f"\nCheck your inventory: {inventory}")
    item_offer = input("Type the exact name of the item you claim to offer the giant: ")

    if item_offer in inventory:
        print(f"\nYou hand over the {item_offer}. The giant's eyes light up with delight, and he steps aside, satisfied.")
        inventory.remove(item_offer)
        points += 30
        print(f"Quest 2 Complete! You gained 30 points. Total Score: {points}")
    else:
        print(f"\nYou claim to offer the {item_offer}, but you don't actually have it! The giant sees through your bluff instantly.")
        print("Enraged by the deception, he crushes you where you stand. GAME OVER!!!!!")
        print(f"Your final score was {points} and your remaining items included {inventory}")
        sys.exit()

else:
    print("\nYou froze in panic and didn't act fast enough! The giant squashes you.")
    print("GAME OVER!!!!!")
    print(f"Your final score was {points} and your remaining items included {inventory}")
    sys.exit()

# THIRD QUEST
print("\n----------------------------------------")
print("QUEST 3: Goblin King and Scarlet Red Stone")
print("----------------------------------------")
print("You push deeper into the cave and... here it is. A room full of gold, silver, and expensive stones.")
print("In the middle of it is a throne where the Goblin King is awaiting.")
print("Goblin King: 'I have been awaiting you. I am impressed you made it so far. I will reward you with this red diamond. It is worth 1000 Doubloons.'")
print("Goblin King: 'Tell me this. If you wish to take this stone from me, you must give me something in return.'")

print(f"\nCheck your inventory: {inventory}")
print("1. Offer an item from your inventory")
print("2. Offer your remaining gold")
print("3. Try to steal the red stone by force")

king_choice = input("\nWhat is your offer? (Enter 1, 2, or 3): ")

if king_choice == "1":
    print("\nYou reach into your bag and show your items to the Goblin King.")
    item_offer = input("Type the exact name of the item you want to give him: ")
    
    if item_offer in inventory:
        inventory.remove(item_offer)
        print(f"\nThe Goblin King accepts the {item_offer} with a greedy grin!")
        print("He hands you the Scarlet Red Stone.")
        inventory.append("Scarlet Red Stone")
        points += 100
        wallet+= 1000
        print("\nVICTORY! You have successfully completed your quest and acquired the ultimate treasure.")
        print(f"Final Score: {points}")
        print(f"Your wallet: {wallet}")
        print(f"Final Inventory: {inventory}")
        print(f"Remaining Gold: {wallet} Doubloons")
    else:
        print("\nYou do not have that item in your inventory! The king gets enraged by your trickery.")
        print("The guards seize you. GAME OVER.")
        print(f"Your final score was {points}.")
        sys.exit()

elif king_choice == "2":
    gold_offer = int(input("How many Doubloons do you offer? "))
    if gold_offer <= wallet:
        wallet -= gold_offer
        print(f"\nYou hand over {gold_offer} Doubloons. The Goblin King cackles with delight and hands over the stone.")
        inventory.append("Scarlet Red Stone")
        points += 100
        wallet+= 1000
        print("\nVICTORY! You have successfully completed your quest and acquired the ultimate treasure.")
        print("Your wallet: {wallet}")
        print(f"Final Score: {points}")
        print(f"Remaining Gold: {wallet} Doubloons")
        print(f"Final Inventory: {inventory}")
    else:
        print("\nYou tried to offer more gold than you actually own! The king calls his guards.")
        print("GAME OVER.")
        print(f"Your final score was {points}.")
        sys.exit()

elif king_choice == "3":
    print("\nYou lunge forward to grab the stone, but the Goblin King vanishes in a puff of smoke!")
    print("A trapdoor springs open beneath your feet, dropping you out of the mountain.")
    print("You survived, but failed to claim the prize. GAME OVER.")
    print(f"Your final score was {points}.")
    sys.exit()

else:
    print("\nIndecisive and paralyzed by fear, you stand frozen. The guards escort you out.")
    print("GAME OVER.")
    print(f"Your final score was {points}.")
    sys.exit()