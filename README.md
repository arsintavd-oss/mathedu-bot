# MathEdu Bot - Chatbot AI Pendidikan Matematika

MathEdu Bot adalah chatbot berbasis AI untuk membantu pengguna belajar matematika dengan bahasa Indonesia yang sederhana.

## Use Case
Education bot untuk pembelajaran matematika.

## Fitur
- Chatbot berbasis LLM Gemini.
- Dibuat dengan Streamlit.
- Gaya bahasa bisa dipilih: santai, formal, atau seperti guru privat.
- Jenjang pengguna bisa dipilih: SD, SMP, SMA, Mahasiswa, Umum.
- Ada pengaturan parameter model: temperature, top-p, dan maksimal panjang jawaban.
- Ada memory percakapan menggunakan session_state.
- Ada rekomendasi latihan di akhir jawaban.

## File Project
- `app.py` : kode utama aplikasi.
- `requirements.txt` : daftar library yang dibutuhkan.
- `.streamlit/config.toml` : pengaturan tampilan.
- `.gitignore` : agar file rahasia tidak masuk ke GitHub.

## Cara Menjalankan Lokal
1. Install Python.
2. Buka folder project di terminal.
3. Jalankan:

```bash
pip install -r requirements.txt
```

4. Buat folder `.streamlit`, lalu buat file `secrets.toml` di dalamnya.
5. Isi file `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "ISI_API_KEY_ANDA_DI_SINI"
```

6. Jalankan aplikasi:

```bash
streamlit run app.py
```

## Cara Deploy ke Streamlit Community Cloud
1. Upload semua file project ke repository GitHub.
2. Buka Streamlit Community Cloud.
3. Pilih repository GitHub.
4. Main file path: `app.py`.
5. Pada bagian Secrets, isi:

```toml
GEMINI_API_KEY = "ISI_API_KEY_ANDA_DI_SINI"
```

6. Klik Deploy.

## Contoh Pertanyaan
- Jelaskan konsep fungsi kuadrat dengan bahasa sederhana.
- Bantu saya menyelesaikan soal: 2x + 5 = 17.
- Buatkan 3 latihan soal persamaan linear untuk siswa SMP.
- Apa bedanya mean, median, dan modus?
