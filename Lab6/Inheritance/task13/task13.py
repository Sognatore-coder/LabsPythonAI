class Weapon:
    def __init__(self, name, damage, range_):
        self.name, self.dmg, self.r = name, damage, range_
    
    def __str__(self): return self.name

class BaseCharacter:
    def __init__(self, x, y, hp):
        self.x, self.y, self.hp = x, y, hp
    
    def is_alive(self): return self.hp > 0
    
    def get_coords(self): return (self.x, self.y)

class MainHero(BaseCharacter):
    def __init__(self, x, y, name, hp):
        super().__init__(x, y, hp)
        self.name, self.inventory = name, []
    
    def add_weapon(self, weapon):
        if isinstance(weapon, Weapon):
            self.inventory.append(weapon)
            print(f"{self.name} подобрал {weapon.name}")
        else:
            print("Это не оружие")
    
    def attack(self, target):
        if not self.inventory:
            print("Нет оружия для атаки!")
            return
        weapon = self.inventory[0]
        dist = ((self.x - target.x)**2 + (self.y - target.y)**2)**0.5
        if dist <= weapon.r:
            target.hp -= weapon.dmg
            print(f"Удар по цели! HP цели: {max(0, target.hp)}")
        else:
            print("Цель слишком далеко")


hero = MainHero(0, 0, "Артур Бойл", 100)
enemy = BaseCharacter(3, 4, 50) 
sword = Weapon("Меч", 15, 2)
bow = Weapon("Лук", 10, 10)


hero.add_weapon(sword)
hero.attack(enemy)

hero.add_weapon(bow)
hero.inventory.reverse()
hero.attack(enemy)

print(f"Враг жив: {enemy.is_alive()}") 
