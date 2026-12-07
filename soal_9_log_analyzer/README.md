# Soal 3 (Bonus Challenge) - Log Analyzer

Konsep: function, file handling (baca dan tulis), string parsing, error handling, namespace scope

## Latar belakang

Aplikasi menulis catatan kejadian (log) ke sebuah file teks. File log bisa berisi ribuan baris, jadi tidak praktis dibaca satu per satu.
Tugasmu membuat alat kecil yang membaca file log, menghitung ringkasannya, lalu menuliskan **laporan** ke file lain.

## Format file log

Setiap baris log berbentuk:

```
<timestamp> | <LEVEL> | <message>
```

Contoh (`sample.log` sudah disediakan):

```
2026-12-01 10:00:01 | INFO | Server started
2026-12-01 10:05:10 | WARNING | Disk usage at 85%
2026-12-01 10:15:32 | ERROR | Database timeout
this line is broken

2026-12-01 10:20:00 | DEBUG | Verbose message
2026-12-01 10:21:00 | INFO | User login | user=alice
2026-12-01 10:30:45 | ERROR | Payment failed | order=1234
```

Sebuah baris dianggap **valid** jika:

1. Setelah dipecah dengan pemisah `" | "` (spasi, garis tegak, spasi), terdapat **tiga bagian**: timestamp, level, dan message.
2. Timestamp terdiri dari **tepat 19 karakter**.
3. Level ada di dalam `VALID_LEVELS` (huruf besar, persis sama).

Message adalah **semua teks setelah pemisah kedua**, sehingga message boleh mengandung `" | "` lagi (lihat baris `User login | user=alice`).

## Fungsi yang harus kamu buat

Variabel global `VALID_LEVELS = ("INFO", "WARNING", "ERROR")` sudah disediakan di `solution.py`.
**Gunakan `VALID_LEVELS` itu**, jangan menulis ulang daftar levelnya di dalam fungsi.

### Fungsi 1 - `parse_line(line)`

Memecah satu baris menjadi tuple `(timestamp, level, message)`. Mengembalikan `None` jika baris tidak valid.
Baris boleh berakhiran newline `\n`, dan newline itu bukan bagian dari message.

| Input | Output |
| --- | --- |
| `"2026-12-01 10:00:01 \| INFO \| Server started"` | `("2026-12-01 10:00:01", "INFO", "Server started")` |
| `"2026-12-01 10:30:45 \| ERROR \| Payment failed \| order=1234"` | `("2026-12-01 10:30:45", "ERROR", "Payment failed \| order=1234")` |
| `"2026-12-01 10:20:00 \| DEBUG \| Verbose message"` | `None` (level tidak dikenal) |
| `"this line is broken"` | `None` |

### Fungsi 2 - `analyze_log(log_path)`

Membaca file log dan mengembalikan dictionary dengan **empat key**:

| Key | Isi |
| --- | --- |
| `"total"` | jumlah baris yang valid |
| `"levels"` | dictionary jumlah baris valid per level. **Semua** level di `VALID_LEVELS` harus ada, termasuk yang jumlahnya 0 |
| `"first_error"` | tuple `(timestamp, message)` dari baris valid pertama yang berlevel `"ERROR"`, atau `None` jika tidak ada |
| `"malformed"` | jumlah baris **tidak valid** |

- **Baris kosong** (atau hanya berisi spasi) diabaikan, bukan dihitung sebagai malformed.
- Jika file **tidak ditemukan**, kembalikan `None`.

Hasil untuk `sample.log`:

```python
{
    "total": 5,
    "levels": {"INFO": 2, "WARNING": 1, "ERROR": 2},
    "first_error": ("2026-12-01 10:15:32", "Database timeout"),
    "malformed": 2,
}
```

### Fungsi 3 - `write_report(result, report_path)`

Menulis hasil `analyze_log` ke file teks. Isi lama file ditimpa. Format laporan:

```
LOG REPORT
total lines   : 5
INFO          : 2
WARNING       : 1
ERROR         : 2
malformed     : 2
first error   : 2026-12-01 10:15:32 | Database timeout
```

- Baris pertama persis `LOG REPORT`.
- Urutan baris seperti di atas. Level ditulis dengan urutan INFO, WARNING, ERROR.
- Jika tidak ada error, baris terakhir menjadi `first error   : none`.
- Jumlah spasi di sekitar tanda `:` tidak dinilai ketat, tetapi isinya harus sama.

## Mencoba langsung

Bagian `if __name__ == "__main__":` di `solution.py` sudah disediakan. Setelah ketiga fungsi selesai:

```bash
cd soal_3_bonus_log_analyzer
python solution.py
```

Lalu buka `report.txt` yang terbentuk.

## Ketentuan

- Jangan `import` library apa pun.
- Jangan mengubah nama fungsi dan parameter yang sudah disediakan.

## Cara Mengecek

```bash
pytest tests/test_soal_3.py
```

## Petunjuk

<details>
<summary>Petunjuk 1 - Pecah menjadi tiga fungsi kecil</summary>

Bayangkan seorang petugas jaga yang membaca buku catatan kejadian: ia memeriksa **setiap baris** (`parse_line`), memberi **tanda tally** di papan (`analyze_log`), lalu menyalin hasil tally ke **kertas laporan** (`write_report`).

Jejak `analyze_log` untuk tiga baris pertama `sample.log`:

| Langkah | Input (baris) | Proses | Hasil sementara |
| --- | --- | --- | --- |
| 1 | `... \| INFO \| Server started` | `parse_line` valid, tambah `total` dan `INFO` | `total=1`, `INFO=1` |
| 2 | `... \| ERROR \| Database timeout` | valid, tambah `ERROR`, ini error pertama, simpan | `ERROR=1`, `first_error=(...)` |
| 3 | `this line is broken` | `parse_line` mengembalikan `None`, tambah `malformed` | `malformed=1` |

</details>

<details>
<summary>Petunjuk 2 - Jebakan yang sering terjadi</summary>

- `text.split(" | ", 2)` membatasi pemisahan paling banyak **2 kali**. Coba bandingkan hasilnya dengan `text.split(" | ")` pada baris yang message-nya mengandung `|`.
- `line.rstrip("\n")` membuang newline di akhir baris, sedangkan `line.strip()` membuang semua spasi di kedua sisi.
- Untuk membuat dictionary berisi semua level dengan nilai awal 0 dari sebuah tuple, kamu bisa memakai dictionary comprehension: `{level: 0 for level in VALID_LEVELS}`.
- Membuka file dengan mode `"w"` menimpa isi lama. Mode `"a"` menambahkan di akhir file.
- `open()` pada file yang tidak ada melempar `FileNotFoundError`. Tangkap dengan `try-except`.

</details>

<details>
<summary>Petunjuk 3 - Kenapa memakai VALID_LEVELS global?</summary>

Jika daftar level ditulis ulang di setiap fungsi, kamu harus mengubahnya di banyak tempat saat ada level baru (misalnya `"DEBUG"`).
Dengan satu variabel global, cukup ubah satu tempat, dan semua fungsi yang **membaca** `VALID_LEVELS` langsung mengikutinya.
Membaca variabel global dari dalam fungsi tidak memerlukan kata kunci `global`.

</details>
