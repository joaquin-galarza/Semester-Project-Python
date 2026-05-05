import random
# Joaquin Galarza - IS-2053-010-202620 - Programming 1 - Final Coding Semester Project - May 4th, 2026
# This is a short text based game where the player is an adventurer who must navigate through a series of rooms and both fight enemies and solve puzzles to succeed.

# This will display the introductory banner
def startup_banner():
    print("--------------------------------")
    print("Welcome to Trials of the Tomb!")
    print("--------------------------------")
# This will create a player character using their chosen name and set their base hit points, attack, and defense stats

def create_player():
    name = input("Enter your character's name: ").strip()
    if not name:
        name = "Adventurer"
    player = {
        "name": name,
        "hp":100,
        "attack":20,
        "defense":0,
        "current_room": 1,
        "inventory": [],
    }
    return player

#This function will display the player's inventory
def display_inventory(player):
    print(f"Inventory: {player['inventory']}")

#This function will add items to the player's inventory
def add_to_inventory(player, item):
    player['inventory'].append(item)
    print(f"You have added {item} to your inventory.")

#This function will remove items from the player's inventory
def remove_from_inventory(player, item):
    player['inventory'].remove(item)
    print(f"You have removed {item} from your inventory.")

#This function will create the first room and the items in it
def create_room_1():
    room = {
        "name": "room 1",
        "description": "You walk in to a dark chamber with a large statue in the center. You notice a wooden chest in the corner as well as a locked door with a keyhole.",
        "ground_items": ["key"],
        "door_locked": True,
        "containers": {
            "chest": {
                "locked": False,
                "items": ["healing potion"]
            }
        }    
    }
    return room

#These next three functions will create the enemies that the player will fight this includes their stats as well
def create_skeleton():
    skeleton = {
        "name": "Skeleton",
        "hp": 35,
        "attack": 25,
        "defense": 0,
    }
    return skeleton

def create_zombie():
    zombie = {
        "name": "Zombie",
        "hp": 30,
        "attack": 25,
        "defense": 5,
    }
    return zombie

def create_vampire():
    vampire = {
        "name": "Vampire",
        "hp": 40,
        "attack": 20,
        "defense": 10,
    }
    return vampire

#This function randomizes which enemies the player fights in the arena
def create_random_enemy():
    enemies = [create_skeleton(), create_zombie(), create_vampire()]
    return random.choice(enemies)

#This function checks if the player has a healing potion and alters their hit point value accordingly with respect to their maximum hit points
def use_potion(player, heal_amount=30):
    if "healing potion" in player["inventory"]:
        old_hp = player["hp"]
        player["hp"] = min(100, player["hp"] + heal_amount)
        player["inventory"].remove("healing potion")
        healed_for = player["hp"] - old_hp
        print(f"You used a healing potion and restored {healed_for} HP. Current HP: {player['hp']}")
        return True
    print("You don't have a healing potion.")
    return False

# This function creates the second room and sets the number of enemies defeated required to open the door
def create_room_2():
    room = {
        "name": "room 2 - arena",
        "description": "You step into a stone arena. The door ahead is locked and blood stains the floor.",
        "door_locked": True,
        "kills_needed": 3,
        "kills": 0,
        "key_name": "arena key",
    }
    return room

# This function manages the combat features combat actions and manages victories and defeats
def fight_enemy(player, enemy):
    print(f"\nA {enemy['name']} enters the arena!")
    while player["hp"] > 0 and enemy["hp"] > 0:
        print(f"Your HP: {player['hp']} | {enemy['name']} HP: {enemy['hp']}")
        action = input("Choose action (attack / heal): ").strip().lower()

        if action == "attack":
            player_damage = max(1, player["attack"] - enemy["defense"])
            enemy["hp"] -= player_damage
            print(f"You hit the {enemy['name']} for {player_damage} damage.")
        elif action == "heal":
            use_potion(player)
        else:
            print("Invalid action. Choose attack or heal.")
            continue

        if enemy["hp"] <= 0:
            print(f"You defeated the {enemy['name']}!")
            return True

        enemy_damage = max(1, enemy["attack"] - player["defense"])
        player["hp"] -= enemy_damage
        print(f"The {enemy['name']} hits you for {enemy_damage} damage.")

    if player["hp"] <= 0:
        print("Your HP dropped to 0. Game Over.")
        return False
    return True

#This will ask the player what they want to do in room 1 by giving action choices and managing the player decisions
#It uses the player's inventory to manage items they have acquired in order to open the door and gets them comfortable with the game's mechanics before the real game starts
def prompt_room_actions(player,room):
    print(room["description"])
    print("You walk towards the chest with the key beside it.")
    if "key" in room["ground_items"]:
        print("There is a key on the ground.")

    while player["hp"] > 0:
        action = input("\nWhat do you want to do? (open chest / pick up key / open door / view inventory / use potion / quit): ").lower().strip()
        
        if action == "open chest":
            chest = room["containers"]["chest"]
            if chest["locked"]:
                print("The chest is locked.")
            elif chest["items"]:
                print(f"You open the chest and find: {chest['items']}")
                for item in chest["items"]:
                    add_to_inventory(player, item)
                chest["items"].clear()
            else:
                print("The chest is empty.")
        elif action == "pick up key":
            if "key" in room["ground_items"]:
                room["ground_items"].remove("key")
                player["inventory"].append("key")
                print("You picked up the key.")
            else:
                print("There is no key on the ground.")
        elif action == "open door":
            if not room["door_locked"]:
                print("The door is already open. You move to the next room.")
                break
            if "key" in player["inventory"]:
                room["door_locked"] = False
                print("You use the key to unlock and open the door. You move to the next room.")
                break
            else:
                print("The door is locked. You need a key.")
        elif action == "view inventory":
            print(f"Inventory: {player['inventory']}")
        elif action == "use potion":
            use_potion(player)
        elif action == "quit":
            break
        else:
            print("That is not a valid command.")

    if player["hp"] <= 0:
        print("Your HP dropped to 0. Game Over.")

# This function manages the second room, the arena, by creating enemies and giving stats to victorious players. It also counts the wins in order to meet the door opening requirement. 
# This function is also in charge of the out of combat actions while in room 2
def prompt_room_2_arena(player, room):
    print(f"\n{room['description']}")
    print("Defeat 3 enemies to earn the arena key and open the door.")

    while player["hp"] > 0:
        action = input("\nArena action (fight / open door / view inventory / use potion / quit): ").strip().lower()

        if action == "fight":
            enemy = create_random_enemy()
            survived = fight_enemy(player, enemy)
            if not survived:
                break

            room["kills"] += 1
            add_to_inventory(player, "healing potion")
            buff = random.choice(["attack", "defense"])
            if buff == "attack":
                player["attack"] += 10
                print("You gain a +10 attack buff!")
            else:
                player["defense"] += 4
                print("You gain a +4 defense buff!")
            print(f"Enemy slain! Arena kills: {room['kills']}/{room['kills_needed']}")

            if room["kills"] == room["kills_needed"]:
                add_to_inventory(player, room["key_name"])
                print(f"The crowd roars as a {room['key_name']} drops into your hands.")
            elif room["kills"] > room["kills_needed"]:
                print("More enemies rush in. You can keep fighting or escape through the door.")

        elif action == "open door":
            if room["key_name"] in player["inventory"]:
                room["door_locked"] = False
                print("You unlock the arena door and move forward.")
                break
            print("The arena door is locked. Defeat 3 enemies to get the key.")

        elif action == "view inventory":
            display_inventory(player)

        elif action == "use potion":
            use_potion(player)

        elif action == "quit":
            break

        else:
            print("That is not a valid command.")

    if player["hp"] <= 0:
        print("Your HP dropped to 0. Game Over.")

# This function creates the third room and sets the riddle and boss defeated statuses to false
def create_room_3():
    room = {
        "name": "room 3 - bone sanctum",
        "description": "You enter a chamber with a massive pile of bones in the center. The atmosphere is filled with lingering dread.",
        "riddle_solved": False,
        "boss_defeated": False,
    }
    return room

# This function manages the riddle solving feature by giving the player the riddle and checking if they answer correctly
def solve_bone_riddle():
    print("\nA whisper rises from the bones:")
    print('"I have keys but no locks, space but no rooms, and you can enter but not go inside. What am I?"')
    answer = input("Your answer: ").strip().lower()
    valid_answers = {"keyboard", "a keyboard"}
    return answer in valid_answers

# This function creates the boss of the final room and sets their stats
def create_giant_skeleton_boss():
    boss = {
        "name": "Giant Skeleton",
        "hp": 120,
        "attack": 35,
        "defense": 15,
    }
    return boss

# This function manages the final room by giving the player actions and beginning the boss fight if the riddle is solved then runs the combat feature
def prompt_room_3_final(player, room):
    print(f"\n{room['description']}")
    print("Solve the riddle to awaken the final challenge.")

    while player["hp"] > 0 and not room["boss_defeated"]:
        action = input("\nFinal room action (solve riddle / fight boss / view inventory / use potion / quit): ").strip().lower()

        if action == "solve riddle":
            if room["riddle_solved"]:
                print("You already solved the riddle. The bones shake with fury.")
                continue
            if solve_bone_riddle():
                room["riddle_solved"] = True
                print("Correct. The pile of bones rises into a Giant Skeleton!")
            else:
                player["hp"] -= 10
                print("Wrong answer. The chamber trembles, and you feel something inside you drain away. -10 hp.")

        elif action == "fight boss":
            if not room["riddle_solved"]:
                print("A force blocks you. Solve the riddle first.")
                continue
            boss = create_giant_skeleton_boss()
            survived = fight_enemy(player, boss)
            if survived:
                room["boss_defeated"] = True
                print("You shatter the Giant Skeleton and claim victory in Trials of the Tomb!")
            else:
                break

        elif action == "view inventory":
            display_inventory(player)

        elif action == "use potion":
            use_potion(player)

        elif action == "quit":
            break

        else:
            print("That is not a valid command.")

    if player["hp"] <= 0:
        print("Your HP dropped to 0. Game Over.")

# This is the main function that runs the game by prompting the player to being and then running the previous functions to progress through the game
def main():
    startup_banner()
    player = create_player()
    print(f"Welcome, {player['name']}! You have {player['hp']} hit points and {player['defense']} defense and {player['attack']} attack.")
    start = input("Are you ready to begin? y/n ").strip().lower()
    if start == "y":
        print("Starting...")
        room_1 = create_room_1()
        prompt_room_actions(player, room_1)
        if player["hp"] > 0 and not room_1["door_locked"]:
            room_2 = create_room_2()
            prompt_room_2_arena(player, room_2)
            if player["hp"] > 0 and not room_2["door_locked"]:
                room_3 = create_room_3()
                prompt_room_3_final(player, room_3)
    else:
        print("Okay, maybe later.")

if __name__ == "__main__":
    main()