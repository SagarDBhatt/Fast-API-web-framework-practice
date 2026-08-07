from entity.Enemy import *

if __name__ == "__main__":
    print("Running the main thread!")
    
    enemy_zombie = Enemy(type_of_enemy="Zombie", attack=10, health=100)
    print(f"Zombie object created - {enemy_zombie.type_of_enemy}, {enemy_zombie.attack}, {enemy_zombie.health}")