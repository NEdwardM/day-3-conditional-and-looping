# Soal 3 (Bonus Challenge) - Log Analyzer
# Baca instruksi lengkap di README.md pada folder ini.

# Daftar level log yang dianggap valid (didefinisikan di level global).
VALID_LEVELS = ("INFO", "WARNING", "ERROR")


def parse_line(line):
    """
    Pecah satu baris log menjadi (timestamp, level, message).
    Kembalikan None jika baris tidak valid.
    """
    # TODO
    pass


def analyze_log(log_path):
    """
    Baca file log dan kembalikan dictionary ringkasan.
    Kembalikan None jika file tidak ditemukan.
    """
    # TODO
    pass


def write_report(result, report_path):
    """
    Tulis ringkasan (hasil analyze_log) ke file teks laporan.
    """
    # TODO
    pass


if __name__ == "__main__":
    result = analyze_log("sample.log")
    if result is None:
        print("File log tidak ditemukan")
    else:
        write_report(result, "report.txt")
        print("Laporan ditulis ke report.txt")
