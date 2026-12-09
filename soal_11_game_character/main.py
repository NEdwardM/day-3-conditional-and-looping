# Soal 1 - Game Character (class, object, __init__, self, method, inheritance)
# Baca instruksi lengkap di README.md pada folder ini.


class Character:
    """Karakter dasar dalam sebuah game."""

    def __init__(self, name, max_hp):
        """
        Simpan name dan max_hp.
        Buat juga atribut hp yang nilai awalnya penuh (sama dengan max_hp).
        """
        self.name = name
        self.hp = max_hp
        self.max_hp = max_hp
    
    def is_alive(self):
        """Kembalikan True jika hp lebih dari 0, selain itu False."""
        if self.hp >0:
            return True
        else:
            return False

    def take_damage(self, amount):
        """Kurangi hp. hp tidak boleh di bawah 0. amount <= 0 diabaikan."""
        if amount >0 and self.is_alive():
            self.hp = max(self.hp - amount, 0)

    def heal(self, amount):
        """
        Tambah hp. hp tidak boleh melebihi max_hp. amount <= 0 diabaikan.
        Karakter yang sudah mati (hp == 0) tidak bisa disembuhkan.
        """
        if amount >0 and self.is_alive():
            self.hp = min(self.hp + amount, self.max_hp)

    def get_info(self):
        """Kembalikan string dengan format 'Arthur | HP: 80/100'."""
        return f"{self.name} | HP: {self.hp}/{self.max_hp}"

# TODO: buat class Mage yang MEWARISI Character.
#
# Mage punya atribut tambahan max_mana dan mana (nilai awal mana penuh),
# serta method cast_spell(target, cost, damage), restore_mana(amount),
# dan get_mana_info().
# Baca detailnya di README.md.

class Mage(Character):
    def __init__(self, name, max_hp, max_mana):
        super().__init__(
            name = name,
            max_hp = max_hp
        )
        self.mana = max_mana
        self.max_mana = max_mana

    def cast_spell(self, target, cost, damage):
        if self.is_alive() and self.mana>=cost:
            self.mana = self.mana - cost
            target.take_damage(damage)
            return True
        else:
            return False
    
    def restore_mana(self, amount):
        if self.is_alive() and amount >0:
            self.mana = min(self.mana + amount, self.max_mana)

    def get_mana_info(self):
        return f"{self.name} | MANA: {self.mana}/{self.max_mana}"


if __name__ == "__main__":
    gandalf = Mage("Gandalf", 80, 50)
    balrog = Character("Balrog", 40)
    orc = Character("Orc", 40)

gandalf.cast_spell(orc, 20, 15)
print(gandalf.get_info())
print(gandalf.get_mana_info())
print(orc.get_info())

gandalf.restore_mana(20)
print(gandalf.get_mana_info())

gandalf.cast_spell(balrog, 50, 80)
print(gandalf.get_info())
print(gandalf.get_mana_info())
print(balrog.get_info())

print(orc.is_alive())
print(balrog.is_alive())