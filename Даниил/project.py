import random

class Character:
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage

    def is_alive(self):
        return self.health > 0

    def take_damage(self, damage):
        self.health = max(0, self.health - damage)
        print(f"{self.name} получает {damage} урона. Здоровье: {self.health}")

    def attack(self, target):
        print(f"{self.name} атакует {target.name}!")
        target.take_damage(self.damage)


class Hero(Character):
    def __init__(self, name):
        super().__init__(name, health=30, damage=8)
        self.potions = 2

    def runaway(self):
        self.health = 0
        print("Ты Сбежал.")
        

    def drink_potion(self):
        if self.potions == 0:
            print("Зелий больше нет!")
            return

        self.health = min(30, self.health + 12)
        self.potions -= 1
        print(f"{self.name} выпил зелье. Здоровье: {self.health}, зелий осталось: {self.potions}")


class Enemy(Character):
    def __init__(self, name, health, damage):
        super().__init__(name, health, damage)


class Goblin(Enemy):
    def __init__(self):
        super().__init__("Гоблин", health=16, damage=4)


class Skeleton(Enemy):
    def __init__(self):
        super().__init__("Скелет", health=22, damage=5)


def fight(hero, enemy):
    print(f"\nНа пути появляется {enemy.name}!")

    while hero.is_alive() and enemy.is_alive():
        print(f"\n{hero.name}: {hero.health} HP | {enemy.name}: {enemy.health} HP")
        print("1 — атаковать")
        print(f"2 — выпить зелье ({hero.potions})")
        print(f"3 — Сбежать")
        choice = input("> ").strip()

        if choice == "1":
            hero.attack(enemy)
        elif choice == "2":
            hero.drink_potion()
        elif choice == "3":
            hero.runaway()
        else:
            print("Выбери 1, 2 или 3.")
            continue

        if enemy.is_alive():
            enemy.attack(hero)

    if hero.is_alive():
        print(f"{enemy.name} повержен!")
        return True

    print("Герой пал в подземелье...")
    return False


def main():
    print("=== Dungeon Code ===")
    hero_name = input("Имя героя: ").strip() or "Искатель"
    hero = Hero(hero_name)

    for enemy in (Goblin(), Skeleton()):
        if not fight(hero, enemy):
            return

    print(f"\n{hero.name} прошёл подземелье! Победа!")


if __name__ == "__main__":
    main()
