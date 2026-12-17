# Verifikasi Tugas LK 4.2 - a710240096-dev

- Branch: `feature/model-dan-admin`
- Pengecekan `'blog'` di `mysite/settings.py` (`INSTALLED_APPS`): Sesuai
- Pengecekan model `Post` di `blog/models.py`: Sesuai
- Pengecekan registrasi `admin.site.register(Post)` di `blog/admin.py`: Sesuai
- Pengujian `makemigrations` & `migrate`: Berhasil
- Pengujian akun superuser & login Django Admin (`http://127.0.0.1:8000/admin/`): Berhasil menambah postingan uji coba
