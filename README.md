# Project Web Socket

<p> 
  Mata Kuliah Pengembangan Aplikasi Berbasis Web <br>
  <strong>Dosen Pengampu:</strong> Moch. Fauzan, S.Kom., M.Kom <br>
  <strong>Created By</strong> Krisna Guntur Pamungkas (241080200051)
</p>

## Gambaran Project

<p>Project ini bertujuan untuk mengintegrasikan aplikasi CRUD dengan proses web scraping yang dikombinasikan melalui komunikasi WebSocket secara real-time. Sistem melakukan scraping data yang mencakup nama negara, ibu kota, jumlah populasi, serta luas wilayah.</p>
<p>Data yang diperoleh kemudian disimpan dalam format JSON dan dimanfaatkan sebagai sumber data utama dalam aplikasi CRUD. Melalui implementasi WebSocket, setiap perubahan atau pembaruan data dapat langsung ditampilkan secara real-time tanpa perlu melakukan refresh halaman.</p>

## Cara Menjalankan Program Via Terminal/Command Prompt

##### 1. Install terlebih dahulu library yang diperlukan untuk menghindari error saat akan menjalankan program

Ketikkan di terminal hal berikut:

```bash
pip install beautifulsoup4 requests flask
```

##### 2. Pastikan sudah masuk ke folder project pada terminal

##### 3. Jalankan program web socket dengan mengetikkan 'python nama_file':

Untuk menjalankan program web scrapping

```bash
python scrapping.py
```

Untuk menjalankan program web socket

```bash
python app.py
```

##### 4. Akses aplikasi

Setelah server berjalan, akan muncul URL (biasanya http://127.0.0.1:5000).
Buka URL tersebut melalui browser.

##### 5. Jangan close terminal agar tetap bisa mengakses website tersebut.
