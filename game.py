import random
from enum import Enum
from typing import Dict, List, Optional
from dataclasses import dataclass

class DamageType(Enum):
    SLASHING = "Рубящий"
    PIERCING = "Колющий"  
    BLUDGEONING = "Дробящий"

@dataclass
class Weapon:
    name: str
    damage: int
    damage_type: DamageType
    
    def __str__(self):
        return f"{self.name} (урон: {self.damage}, тип: {self.damage_type.value})"

# Определение всех видов оружия
WEAPONS = {
    "Меч": Weapon("Меч", 3, DamageType.SLASHING),
    "Дубина": Weapon("Дубина", 3, DamageType.BLUDGEONING),
    "Кинжал": Weapon("Кинжал", 2, DamageType.PIERCING),
    "Топор": Weapon("Топор", 4, DamageType.SLASHING),
    "Копье": Weapon("Копье", 3, DamageType.PIERCING),
    "Легендарный Меч": Weapon("Легендарный Меч", 10, DamageType.SLASHING)
}

class CharacterClass(Enum):
    ROGUE = "Разбойник"
    WARRIOR = "Воин"
    BARBARIAN = "Варвар"

@dataclass
class ClassInfo:
    name: str
    health_per_level: int
    starting_weapon: str
    abilities: Dict[int, str]  # уровень -> описание способности

CLASS_DATA = {
    CharacterClass.ROGUE: ClassInfo(
        "Разбойник", 4, "Кинжал",
        {1: "Скрытая атака", 2: "Ловкость +1", 3: "Яд"}
    ),
    CharacterClass.WARRIOR: ClassInfo(
        "Воин", 5, "Меч", 
        {1: "Порыв к действию", 2: "Щит", 3: "Сила +1"}
    ),
    CharacterClass.BARBARIAN: ClassInfo(
        "Варвар", 6, "Дубина",
        {1: "Ярость", 2: "Каменная кожа", 3: "Выносливость +1"}
    )
}

class Character:
    def __init__(self):
        # Генерация случайных начальных характеристик
        self.strength = random.randint(1, 3)
        self.dexterity = random.randint(1, 3)
        self.endurance = random.randint(1, 3)
        
        # Уровни в каждом классе
        self.class_levels = {
            CharacterClass.ROGUE: 0,
            CharacterClass.WARRIOR: 0,
            CharacterClass.BARBARIAN: 0
        }
        
        self.weapon = None
        self.max_health = 0
        self.current_health = 0
        self.total_level = 0
        self.wins = 0
        
        # Эффекты состояния
        self.poison_damage = 0  # накопленный урон от яда
        self.rage_turns_left = 0  # оставшиеся ходы ярости
        self.first_turn = True  # для порыва к действию
        
    def choose_starting_class(self, char_class: CharacterClass):
        """Выбор начального класса персонажа"""
        self.class_levels[char_class] = 1
        self.total_level = 1
        class_info = CLASS_DATA[char_class]
        
        # Установка начального здоровья
        self.max_health = class_info.health_per_level + self.endurance
        self.current_health = self.max_health
        
        # Установка начального оружия
        self.weapon = WEAPONS[class_info.starting_weapon]
        
        print(f"Создан персонаж класса {class_info.name}")
        print(f"Характеристики: Сила {self.strength}, Ловкость {self.dexterity}, Выносливость {self.endurance}")
        print(f"Здоровье: {self.max_health}")
        print(f"Оружие: {self.weapon}")
        
    def level_up(self, char_class: CharacterClass):
        """Повышение уровня в выбранном классе"""
        if self.total_level >= 3:
            print("Достигнут максимальный уровень!")
            return
            
        self.class_levels[char_class] += 1
        self.total_level += 1
        class_info = CLASS_DATA[char_class]
        
        # Увеличение здоровья
        health_increase = class_info.health_per_level + self.endurance
        self.max_health += health_increase
        
        # Применение бонусов класса
        level = self.class_levels[char_class]
        if char_class == CharacterClass.ROGUE and level == 2:
            self.dexterity += 1
        elif char_class == CharacterClass.WARRIOR and level == 3:
            self.strength += 1
        elif char_class == CharacterClass.BARBARIAN and level == 3:
            self.endurance += 1
            
        ability = class_info.abilities.get(level, "Нет способности")
        print(f"Повышен уровень! Класс: {class_info.name} {level}")
        print(f"Получена способность: {ability}")
        print(f"Здоровье увеличено на {health_increase} (текущее максимальное: {self.max_health})")
        
    def get_base_damage(self):
        """Базовый урон = урон оружия + сила"""
        return self.weapon.damage + self.strength
        
    def has_ability(self, char_class: CharacterClass, level: int):
        """Проверка наличия способности класса"""
        return self.class_levels[char_class] >= level
        
    def reset_combat_state(self):
        """Сброс состояния боя"""
        self.poison_damage = 0
        self.rage_turns_left = 0
        self.first_turn = True
        
    def __str__(self):
        classes = []
        for char_class, level in self.class_levels.items():
            if level > 0:
                classes.append(f"{CLASS_DATA[char_class].name} {level}")
        
        class_str = " / ".join(classes)
        return f"{class_str} (Сила: {self.strength}, Ловкость: {self.dexterity}, Выносливость: {self.endurance}, Здоровье: {self.current_health}/{self.max_health})"

class Monster:
    def __init__(self, name: str, health: int, weapon_damage: int, strength: int, 
                 dexterity: int, endurance: int, special_ability: str = None,
                 reward_weapon: str = None):
        self.name = name
        self.max_health = health
        self.current_health = health
        self.weapon_damage = weapon_damage
        self.strength = strength
        self.dexterity = dexterity
        self.endurance = endurance
        self.special_ability = special_ability
        self.reward_weapon = reward_weapon
        
        # Специальные состояния
        self.turn_count = 0
        
    def get_base_damage(self):
        """Базовый урон монстра"""
        return self.weapon_damage + self.strength
        
    def __str__(self):
        return f"{self.name} (Здоровье: {self.current_health}/{self.max_health})"

# Определение всех монстров
def create_monsters():
    return [
        Monster("Гоблин", 5, 2, 1, 1, 1, None, "Кинжал"),
        Monster("Скелет", 10, 2, 2, 2, 1, "Уязвимость к дробящему", "Дубина"),
        Monster("Слайм", 8, 1, 3, 1, 2, "Иммунитет к рубящему", "Копье"),
        Monster("Призрак", 6, 3, 1, 3, 1, "Скрытая атака", "Меч"),
        Monster("Голем", 10, 1, 3, 1, 3, "Каменная кожа", "Топор"),
        Monster("Дракон", 20, 4, 3, 3, 3, "Огненное дыхание", "Легендарный Меч")
    ]

class CombatSystem:
    @staticmethod
    def calculate_hit_chance(attacker_dex: int, target_dex: int) -> bool:
        """Вычисление попадания атаки"""
        total_dex = attacker_dex + target_dex
        roll = random.randint(1, total_dex)
        return roll > target_dex
        
    @staticmethod
    def apply_character_attack_effects(character: Character, base_damage: int, target) -> int:
        """Применение эффектов атаки персонажа"""
        damage = base_damage
        
        # Порыв к действию воина (1 уровень)
        if character.first_turn and character.has_ability(CharacterClass.WARRIOR, 1):
            damage += character.weapon.damage
            print("Порыв к действию! Двойной урон оружием!")
            
        # Ярость варвара (1 уровень)
        if character.has_ability(CharacterClass.BARBARIAN, 1):
            if character.rage_turns_left > 0:
                if character.rage_turns_left >= 1:
                    damage += 2
                    print("Ярость! +2 к урону!")
                character.rage_turns_left -= 1
            else:
                # Начало ярости в первые 3 хода
                turn = 4 - character.rage_turns_left if character.rage_turns_left < 0 else 1
                if turn <= 3:
                    damage += 2
                    character.rage_turns_left = 3 - turn
                    print("Ярость! +2 к урону!")
                elif turn > 3:
                    damage -= 1
                    print("Усталость после ярости! -1 к урону!")
                    
        # Скрытая атака разбойника (1 уровень)
        if character.has_ability(CharacterClass.ROGUE, 1):
            if character.dexterity > target.dexterity:
                damage += 1
                print("Скрытая атака! +1 к урону!")
                
        character.first_turn = False
        return damage
        
    @staticmethod
    def apply_monster_attack_effects(monster: Monster, base_damage: int, target) -> int:
        """Применение эффектов атаки монстра"""
        damage = base_damage
        
        # Скрытая атака призрака
        if monster.name == "Призрак":
            if monster.dexterity > target.dexterity:
                damage += 1
                print("Призрак использует скрытую атаку! +1 к урону!")
                
        # Огненное дыхание дракона (каждый 3-й ход)
        if monster.name == "Дракон":
            monster.turn_count += 1
            if monster.turn_count % 3 == 0:
                damage += 3
                print("Дракон дышит огнём! +3 к урону!")
                
        return damage
        
    @staticmethod
    def apply_defense_effects(defender, attacker, damage: int, weapon_type: DamageType) -> int:
        """Применение защитных эффектов"""
        final_damage = damage
        
        if isinstance(defender, Character):
            # Щит воина (2 уровень)
            if defender.has_ability(CharacterClass.WARRIOR, 2):
                if defender.strength > attacker.strength:
                    final_damage = max(0, final_damage - 3)
                    print("Щит! -3 к получаемому урону!")
                    
            # Каменная кожа варвара (2 уровень)
            if defender.has_ability(CharacterClass.BARBARIAN, 2):
                final_damage = max(0, final_damage - defender.endurance)
                print(f"Каменная кожа! -{defender.endurance} к получаемому урону!")
                
        elif isinstance(defender, Monster):
            # Специальные защиты монстров
            if defender.name == "Скелет" and weapon_type == DamageType.BLUDGEONING:
                final_damage *= 2
                print("Скелет получает двойной урон от дробящего оружия!")
            elif defender.name == "Слайм" and weapon_type == DamageType.SLASHING:
                final_damage = 0
                print("Слайм не получает урона от рубящего оружия!")
            elif defender.name == "Голем":
                final_damage = max(0, final_damage - defender.endurance)
                print(f"Каменная кожа голема! -{defender.endurance} к получаемому урону!")
                
        return final_damage

class Game:
    def __init__(self):
        self.character = None
        self.monsters = create_monsters()
        
    def create_character(self):
        """Создание нового персонажа"""
        self.character = Character()
        
        print("\n=== СОЗДАНИЕ ПЕРСОНАЖА ===")
        print("Выберите класс:")
        print("1. Разбойник")
        print("2. Воин") 
        print("3. Варвар")
        
        while True:
            try:
                choice = int(input("Введите номер класса (1-3): "))
                if choice == 1:
                    self.character.choose_starting_class(CharacterClass.ROGUE)
                    break
                elif choice == 2:
                    self.character.choose_starting_class(CharacterClass.WARRIOR)
                    break
                elif choice == 3:
                    self.character.choose_starting_class(CharacterClass.BARBARIAN)
                    break
                else:
                    print("Неверный выбор! Введите число от 1 до 3.")
            except ValueError:
                print("Неверный ввод! Введите число.")
                
    def combat(self, monster: Monster) -> bool:
        """Бой между персонажем и монстром. Возвращает True если персонаж победил"""
        print(f"\n=== БОЙ С {monster.name.upper()} ===")
        print(f"Противник: {monster}")
        if monster.special_ability:
            print(f"Особенность: {monster.special_ability}")
        print(f"Ваш персонаж: {self.character}")
        
        # Сброс состояний боя
        self.character.reset_combat_state()
        monster.turn_count = 0
        
        # Определение порядка хода
        character_goes_first = (self.character.dexterity >= monster.dexterity)
        
        turn = 1
        while self.character.current_health > 0 and monster.current_health > 0:
            print(f"\n--- Ход {turn} ---")
            
            if character_goes_first:
                if self._character_attack(monster):
                    return True
                if monster.current_health > 0:
                    if self._monster_attack(monster):
                        return False
            else:
                if self._monster_attack(monster):
                    return False
                if self.character.current_health > 0:
                    if self._character_attack(monster):
                        return True
                        
            # Применение эффектов яда разбойника
            if self.character.poison_damage > 0 and monster.current_health > 0:
                monster.current_health -= self.character.poison_damage
                print(f"Яд наносит {self.character.poison_damage} урона! Здоровье монстра: {monster.current_health}")
                if monster.current_health <= 0:
                    print(f"{monster.name} погибает от яда!")
                    return True
                if self.character.has_ability(CharacterClass.ROGUE, 3):
                    self.character.poison_damage += 1  # яд усиливается каждый ход
                    
            turn += 1
            
        return False
        
    def _character_attack(self, monster: Monster) -> bool:
        """Атака персонажа. Возвращает True если монстр убит"""
        print(f"{self.character} атакует {monster.name}!")
        
        # Проверка попадания
        if not CombatSystem.calculate_hit_chance(self.character.dexterity, monster.dexterity):
            print("Промах!")
            return False
            
        # Вычисление урона
        base_damage = self.character.get_base_damage()
        damage = CombatSystem.apply_character_attack_effects(self.character, base_damage, monster)
        final_damage = CombatSystem.apply_defense_effects(monster, self.character, damage, self.character.weapon.damage_type)
        
        if final_damage > 0:
            monster.current_health -= final_damage
            print(f"Нанесён урон: {final_damage}! Здоровье противника: {monster.current_health}")
            
            # Применение яда разбойника (3 уровень)
            if self.character.has_ability(CharacterClass.ROGUE, 3) and self.character.poison_damage == 0:
                self.character.poison_damage = 1
                print("Цель отравлена!")
        else:
            print("Урон заблокирован!")
            
        return monster.current_health <= 0
        
    def _monster_attack(self, monster: Monster) -> bool:
        """Атака монстра. Возвращает True если персонаж убит"""
        print(f"{monster.name} атакует!")
        
        # Проверка попадания
        if not CombatSystem.calculate_hit_chance(monster.dexterity, self.character.dexterity):
            print("Монстр промахивается!")
            return False
            
        # Вычисление урона
        base_damage = monster.get_base_damage()
        damage = CombatSystem.apply_monster_attack_effects(monster, base_damage, self.character)
        final_damage = CombatSystem.apply_defense_effects(self.character, monster, damage, DamageType.SLASHING)  # предполагаем рубящий урон для простоты
        
        if final_damage > 0:
            self.character.current_health -= final_damage
            print(f"Вы получили урон: {final_damage}! Ваше здоровье: {self.character.current_health}")
        else:
            print("Урон заблокирован!")
            
        return self.character.current_health <= 0
        
    def offer_weapon_replacement(self, monster: Monster):
        """Предложение замены оружия"""
        if not monster.reward_weapon:
            return
            
        new_weapon = WEAPONS[monster.reward_weapon]
        print(f"\n{monster.name} выронил оружие: {new_weapon}")
        print(f"Ваше текущее оружие: {self.character.weapon}")
        
        choice = input("Заменить оружие? (да/нет): ").lower()
        if choice in ['да', 'yes', 'y', 'д']:
            self.character.weapon = new_weapon
            print(f"Оружие заменено на {new_weapon.name}!")
        else:
            print("Оружие оставлено без изменений.")
            
    def level_up_choice(self):
        """Выбор класса для повышения уровня"""
        if self.character.total_level >= 3:
            return
            
        print("\n=== ПОВЫШЕНИЕ УРОВНЯ ===")
        print("Выберите класс для повышения уровня:")
        print("1. Разбойник")
        print("2. Воин")
        print("3. Варвар")
        
        while True:
            try:
                choice = int(input("Введите номер класса (1-3): "))
                if choice == 1:
                    self.character.level_up(CharacterClass.ROGUE)
                    break
                elif choice == 2:
                    self.character.level_up(CharacterClass.WARRIOR)
                    break
                elif choice == 3:
                    self.character.level_up(CharacterClass.BARBARIAN)
                    break
                else:
                    print("Неверный выбор! Введите число от 1 до 3.")
            except ValueError:
                print("Неверный ввод! Введите число.")
                
    def run(self):
        """Основной игровой цикл"""
        print("=== ДОБРО ПОЖАЛОВАТЬ В АВТОБАТТЛЕР ===")
        
        while True:
            if not self.character:
                self.create_character()
                
            # Выбор случайного монстра
            monster = random.choice(self.monsters)
            # Создаём копию монстра для боя
            combat_monster = Monster(
                monster.name, monster.max_health, monster.weapon_damage,
                monster.strength, monster.dexterity, monster.endurance,
                monster.special_ability, monster.reward_weapon
            )
            
            # Бой
            if self.combat(combat_monster):
                print(f"\n🎉 Победа над {combat_monster.name}!")
                self.character.wins += 1
                
                # Восстановление здоровья
                self.character.current_health = self.character.max_health
                print("Здоровье восстановлено!")
                
                # Предложение замены оружия
                self.offer_weapon_replacement(combat_monster)
                
                # Повышение уровня
                self.level_up_choice()
                
                # Проверка условия победы
                if self.character.wins >= 5:
                    print("\n🏆 ПОЗДРАВЛЯЕМ! ВЫ ПРОШЛИ ИГРУ!")
                    print("Вы победили 5 монстров подряд!")
                    break
                    
                print(f"\nПобед: {self.character.wins}/5")
                input("Нажмите Enter для продолжения...")
                
            else:
                print(f"\n💀 Поражение... {combat_monster.name} оказался сильнее.")
                print("Ваш персонаж погиб.")
                
                choice = input("Создать нового персонажа? (да/нет): ").lower()
                if choice in ['да', 'yes', 'y', 'д']:
                    self.character = None
                else:
                    print("Спасибо за игру!")
                    break

if __name__ == "__main__":
    game = Game()
    game.run()
