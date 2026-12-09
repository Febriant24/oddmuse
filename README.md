# OddMuse

Katalog produk OddMuse dibuat dengan Flask. Data produk berada di `app.py`, halaman ada di `templates/index.html`, dan aset statis berada di `static/`.

## Menjalankan secara lokal

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Buka http://127.0.0.1:8080. Untuk memilih port lokal lain, set environment variable `PORT`.

## Deploy ke Render

Konfigurasi Render tersedia di `render.yaml`. Render akan memasang dependensi dari `requirements.txt` dan menjalankan:

```sh
gunicorn app:app --bind 0.0.0.0:$PORT
```

Push proyek ke GitHub, lalu buat Web Service baru di Render dari repository tersebut.

## Deploy ke PythonAnywhere

Pasang dependensi dari `requirements.txt`, lalu arahkan konfigurasi WSGI situs ke variabel `application` di `wsgi.py`.

Google Form untuk permintaan custom dibuka pada tab baru. Tidak ada database atau penyimpanan pesanan di aplikasi ini.
