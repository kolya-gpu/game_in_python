"""
Пример автоматической игры для демонстрации механик
"""

import game
import random

def demo_game():
    """Демонстрационная игра с автоматическими выборами"""
    print("=== ДЕМОНСТРАЦИЯ ИГРЫ ===")
    
    # Создаем персонажа
    character = game.Character()
    print(f"Созданы характеристики: Сила {character.strength}, Ловкость {character.dexterity}, Выносливость {character.endurance}")
    
    # Выбираем случайный класс
    classes = [game.CharacterClass.ROGUE, game.CharacterClass.WARRIOR, game.CharacterClass.BARBARIAN]
    chosen_class = random.choice(classes)
    character.choose_starting_class(chosen_class)
    
    print(f"Персонаж: {character}")
    
    # Демонстрируем способности
    print("\n=== СПОСОБНОСТИ КЛАССОВ ===")
    for char_class in classes:
        class_info = game.CLASS_DATA[char_class]
        print(f"\n{class_info.name}:")
        print(f"  Здоровье за уровень: {class_info.health_per_level}")
        print(f"  Начальное оружие: {class_info.starting_weapon}")
        for level, ability in class_info.abilities.items():
            print(f"  Уровень {level}: {ability}")
    
    # Демонстрируем монстров
    print("\n=== МОНСТРЫ ===")
    monsters = game.create_monsters()
    for monster in monsters:
        print(f"{monster.name}: Здоровье {monster.max_health}, Урон {monster.weapon_damage}, "
              f"Характеристики: {monster.strength}/{monster.dexterity}/{monster.endurance}")
        if monster.special_ability:
            print(f"  Особенность: {monster.special_ability}")
        if monster.reward_weapon:
            print(f"  Награда: {monster.reward_weapon}")
    
    # Демонстрируем оружие
    print("\n=== ОРУЖИЕ ===")
    for name, weapon in game.WEAPONS.items():
        print(f"{weapon}")
    
    print("\n=== ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА ===")
    print("Запустите python game.py для игры!")

if __name__ == "__main__":
    demo_game()
