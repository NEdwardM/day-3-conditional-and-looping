# Soal 3 (Bonus Challenge) - Log Analyzer
# Baca instruksi lengkap di README.md pada folder ini.

# Daftar level log yang dianggap valid (didefinisikan di level global).
VALID_LEVELS = ("INFO", "WARNING", "ERROR")

def parse_line(line):
    """
    Pecah satu baris log menjadi (timestamp, level, message).
    Kembalikan None jika baris tidak valid.
    """
    result = tuple(line.split(" | ", 2))
    if len(result)==3:
      if result[1] in VALID_LEVELS:
        return result
      else:
        return None 
    else:
      return None


def analyze_log(log_path):
    """
    Baca file log dan kembalikan dictionary ringkasan.
    Kembalikan None jika file tidak ditemukan.
    """

    totals = 0
    malformed = 0
    levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    first_error = ()
    
    # try:

    with open(log_path, "r") as file:
     
      for line in file:
        # print(line)
        clean = line.strip()
        parsed = parse_line(clean)
      
        if parsed != None:
          totals += 1
          levels[parsed[1]] += 1
          if levels["ERROR"] == 1 and parsed[1] == "ERROR":
            first_error = (parsed[0], parsed[2])

        else:
          malformed += 1
    # except FileNotFoundError:
    #     return None  
      
      # print(totals)

      data = {
      "total": totals,
      "levels": levels,
      "first_error": first_error,
      "malformed": malformed,  
      }
      return data

def write_report(result, report_path):
    """
    Tulis ringkasan (hasil analyze_log) ke file teks laporan.
    """
    with open(report_path, "w") as file:
      file.write("This completely replaces the old content.\n")
      file.write(f"""
      LOG REPORT
      total lines   : {result["total"]}
      INFO          : {result["levels"]["INFO"]}
      WARNING       : {result["levels"]["WARNING"]}
      ERROR         : {result["levels"]["ERROR"]}
      malformed     : {result["malformed"]}
      first error   : {result["first_error"]}
      """)
    


if __name__ == "__main__":
    result = analyze_log("soal_9_log_analyzer/sample.log")
    if result is None:
        print("File log tidak ditemukan")
    else:
        write_report(result, "soal_9_log_analyzer/report.txt")
        print("Laporan ditulis ke report.txt")
