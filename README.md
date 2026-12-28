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
