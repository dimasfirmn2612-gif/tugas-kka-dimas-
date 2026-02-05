# ================================
# TUGAS KKA 
# ================================

from abc import ABC, abstractmethod


# ===== ABSTRACT CLASS (INTERFACE) =====
class GameUnit(ABC):

    @abstractmethod
    def serang(self, target):
        pass

    @abstractmethod
    def info(self):
        pass


# ===== CLASS HERO (PARENT) =====
class Hero(GameUnit):
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.__hp = hp            # Enkapsulasi (private)
        self.attack_power = attack_power

    # Getter HP
    def get_hp(self):
        return self.__hp

    # Setter HP dengan validasi
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dibatasi 1000.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def info(self):
        print(f"Hero: {self.name} | HP: {self.get_hp()} | Power: {self.attack_power}")

    def serang(self, target):
        print(f"{self.name} menyerang {target.name}!")
        target.diserang(self.attack_power)

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.get_hp()}")


# ===== CLASS MAGE (INHERITANCE) =====
class Mage(Hero):
    def __init__(self, name, hp, attack_power, mana):
        super().__init__(name, hp, attack_power)
        self.mana = mana

    def info(self):
        print(f"{self.name} [Mage] | HP: {self.get_hp()} | Mana: {self.mana}")

    def skill_fireball(self, target):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {target.name}!")
            self.mana -= 20
            target.diserang(self.attack_power * 2)
        else:
            print(f"{self.name} gagal menggunakan skill! Mana tidak cukup.")


# ===== CLASS POLYMORPHISM =====
class Archer(Hero):
    def serang(self, target=None):
        print(f"{self.name} (Archer) memanah dari jauh! Jleb!")


class Fighter(Hero):
    def serang(self, target=None):
        print(f"{self.name} (Fighter) menebas dengan pedang! Slash!")


class Healer(Hero):
    def serang(self, target=None):
        print(f"{self.name} tidak menyerang, tapi menyembuhkan teman!")


# ===== MAIN PROGRAM =====
print("\n--- INFO AWAL HERO ---")
hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)

hero1.info()
hero2.info()

print("\n--- PERTARUNGAN DASAR ---")
hero1.serang(hero2)
hero2.serang(hero1)

print("\n--- UPDATE CLASS HERO (MAGE) ---")
eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)

eudora.info()
eudora.serang(balmond)
eudora.skill_fireball(balmond)

print("\n--- UJI ENKAPSULASI ---")
hero1.set_hp(-50)
print(f"HP Layla setelah validasi: {hero1.get_hp()}")

# Name Mangling (tidak disarankan)
print(f"Akses paksa HP (Name Mangling): {hero1._Hero__hp}")

print("\n--- POLYMORPHISM TEST ---")
pasukan = [
    Mage("Gord", 70, 25, 80),
    Archer("Miya", 90, 18),
    Fighter("Zilong", 120, 25),
    Healer("Rafaela", 85, 5)
]

def serang(self, target=None):
    if target is None:
        print(f"{self.name} menyerang, tapi tidak ada target!")
    else:
        print(f"{self.name} menyerang {target.name}!")
