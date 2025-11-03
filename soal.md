Soal: Mobil dan Lampu Acak
 
Peta kota:
 
     D
     |

A -- B -- C

     |
     E
 
Mobil mulai di A, ingin ke E.

Setiap jalan (A–B, B–C, B–D, B–E) punya lampu lalu lintas.

Setiap lampu berubah acak antara 🔴 merah dan 🟢 hijau setiap detik.

Mobil hanya bisa melihat lampu di jalan yang akan dilewatinya dari posisi sekarang.

Kalau mobil mencoba melewati lampu merah → gagal dan tetap di tempatnya.
 
Tugas:

Buat algoritma yang menjamin mobil bisa mencapai E dari A,

tanpa tahu kapan lampu berubah, hanya dengan informasi lokal dari node tempat mobil berada.
 
 
Aturan tambahan:
 
Mobil boleh mencoba jalan mana pun yang terhubung dengan posisinya sekarang.

Mobil boleh kembali ke node sebelumnya jika tidak ada lampu hijau.

Tidak ada waktu tunggu pasti — lampu bisa berubah kapan saja.

Mobil tidak boleh berhenti selamanya.
 
Tujuan:

Rancang logika yang memastikan mobil pasti sampai ke E, walaupun semua lampu berubah secara acak dan tidak bisa diprediksi.
 
 
Contoh format jawaban (pseudocode):

```python

pos = "A"

visited = set()
 
while pos != "E":

    ....

```
 
 
Inti logikanya:
 
Gunakan strategi mirip depth-first search dengan backtracking

→ coba semua arah yang hijau, kalau gagal mundur, ulangi lagi.

Karena lampu berubah acak tapi tidak permanen merah,

→ suatu saat semua arah akan terbuka, jadi mobil pasti sampai ke E.
 
Kriteria keberhasilan:
 
Mobil tidak berhenti selamanya,

Tidak menerobos lampu merah,

Pada akhirnya pasti mencapai node E.

 