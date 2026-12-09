# Soal 1 - Game Character (class, object, __init__, self, method, inheritance)
# Baca instruksi lengkap di README.md pada folder ini.


class Character:
    """Karakter dasar dalam sebuah game."""

    def __init__(self, name, max_hp):
        """
        Simpan name dan max_hp.
        Buat juga atribut hp yang nilai awalnya penuh (sama dengan max_hp).
        """
        # TODO
        pass

    def take_damage(self, amount):
        """Kurangi hp. hp tidak boleh di bawah 0. amount <= 0 diabaikan."""
        # TODO
        pass

    def heal(self, amount):
        """
        Tambah hp. hp tidak boleh melebihi max_hp. amount <= 0 diabaikan.
        Karakter yang sudah mati (hp == 0) tidak bisa disembuhkan.
        """
        # TODO
        pass

    def is_alive(self):
        """Kembalikan True jika hp lebih dari 0, selain itu False."""
        # TODO
        pass

    def get_info(self):
        """Kembalikan string dengan format 'Arthur | HP: 80/100'."""
        # TODO
        pass


# TODO: buat class Mage yang MEWARISI Character.
#
# Mage punya atribut tambahan max_mana dan mana (nilai awal mana penuh),
# serta method cast_spell(target, cost, damage), restore_mana(amount),
# dan get_mana_info().
# Baca detailnya di README.md.


if __name__ == "__main__":
    # TODO: buat minimal dua Character dan satu Mage, panggil method-nya,
    #       lalu print hasilnya untuk memastikan semuanya berjalan.
    pass
