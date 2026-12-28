# TaskFlow

Aplikasi manajemen tugas pribadi berbasis Flask dan SQLite.

## Menjalankan
Python 3.11 atau lebih baru.

```sh
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Buka http://127.0.0.1:5000. Database dibuat otomatis.
TASKFLOW_DB dapat digunakan untuk mengatur lokasi database.
Aplikasi ini untuk penggunaan lokal, bukan deployment publik.

## Pengujian
```sh
python -m pytest -v
```

## Arsitektur
Route Flask -> TaskService -> TaskRepository -> SQLiteTaskRepository.
Model Task merepresentasikan data. Test service memakai fake repository;
test route memakai database sementara.

## CI
GitHub Actions menjalankan pytest pada push ke branch yang ditentukan
dan pull request menuju main. Bukti eksekusi harus diambil dari run aktual.
## Fitur TaskFlow
- Menambahkan tugas
- Mengelola status tugas
- Pengujian otomatis menggunakan pytest dan GitHub Actions


## Kebutuhan dan user story (tambahan revisi)

| ID | User story | Acceptance criteria |
|---|---|---|
| US-06 / FR-06 | Sebagai pengguna, saya ingin judul tugas divalidasi agar tugas mudah dikenali. | Judul kosong atau hanya spasi ditolak; judul lebih dari 100 karakter ditolak; judul 1–100 karakter setelah trim diterima; input invalid tidak disimpan. |
| US-07 / FR-07 | Sebagai pengguna, saya ingin prioritas tugas divalidasi agar tingkat kepentingan konsisten. | Hanya `low`, `medium`, dan `high` diterima; nilai lain ditolak; nilai default `medium`; input invalid tidak disimpan. |

## Penjelasan SOLID dan kontrak repository

- **Dependency Inversion (DIP):** `TaskService` menerima `TaskRepository` melalui constructor, bukan membuat `SQLiteTaskRepository` sendiri.
- **Liskov Substitution (LSP):** `SQLiteTaskRepository` dan fake repository mengimplementasikan kontrak `add`, `get`, `list`, `update`, dan `delete`. Service menggunakan operasi kontrak tersebut tanpa bergantung pada detail SQLite.
- **Interface Segregation (ISP):** kontrak repository hanya berisi operasi pengelolaan task. `TaskService` tidak membutuhkan `connect`, `cursor`, atau `commit`.
- **Abstract contract:** `TaskRepository` menggunakan `ABC` dan `@abstractmethod`, sehingga tidak dapat diinstansiasi langsung.

### Pengujian kontrak SOLID

`tests/test_solid.py` menguji bahwa kontrak bersifat abstrak, implementasi SQLite dapat digunakan oleh `TaskService` (LSP), dan service dapat berjalan dengan implementasi minimal tanpa API database khusus (ISP).

Jalankan seluruh pengujian dengan:

```sh
python -m pytest tests/ -v
```

CI GitHub Actions menjalankan perintah pytest yang sama. Status keberhasilan hanya dinyatakan setelah run aktual selesai dengan sukses.
