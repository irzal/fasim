# fasim
Finite Automata Simulator
1.	Pengenalan FASIM
Finite Automata Simulator atau FASIM adalah sebuah aplikasi berbasis web yang digunakan untuk mensimulasikan Finite Automata. Dengan menggunakan aplikasi ini seorang pengguna dapat merancang sebuah Finite Automata, baik yang deterministic (DFA) maupun yang non-deterministic (NFA). Pada versi awal ini, FA yang bisa dirancang adalah FA yang berjenis accepter, yaitu FA yang akan menerima atau menolak suatu rangkaian teks masukan (input). Automata yang dihasilkan, dapat dijalankan/disimulasikan untuk menentukan apakah masukan yang diberikan dapat diterima atau tidak.
Aplikasi ini dapat diunduh di laman GIT sebagai berikut:
Aplikasi FASIM ini memiliki beberapa modul, yaitu:
1.	Modul Deterministic Finite Automata (DFA)
2.	Modul Non-Deterministic Finite Automata (NFA)
3.	Modul NFA to DFA converter
4.	Modul DFA minimalizer
Buku Petunjuk Penggunaan ini hanya berfokus pada petunjuk penggunaan Modul DFA dari aplikasi FASIM tersebut.
2.	Modul Deterministic Finite Automata (DFA)
Modul DFA dari FA Simulator ini bertugas untuk membuat sebuah DFA dan menjalankan DFA tersebut berdasarkan string input yang diberikan. DFA yang dibuat oleh modul ini adalah sebuah accepter, sehingga jika DFA tersebut diberikan input, maka yang menjadi output hanyalah pernyataan Benar (True) atau Salah (False).
Pendefinisian DFA dilakukan pada sebuah file teks dengan format sebagai berikut:
Q q0, q1, q2, q3
S 01
I q2
F q1, q2
q0 {q1; q3}
q1 {q1; q0}
q2 {q3; q2}
q3 {q2; q0}
Kode 1 Format File Masukan
Baris pertama pada file teks tersebut diawali dengan huruf Q sebagai penanda baris untuk mendefinisikan daftar status (state) yang akan ada pada DFA. Pada contoh di atas, baris Q tersebut menyatakan bahwa DFA yang akan dibuat akan memiliki 4 status yaitu q0, q1, q2, dan q3.
Baris kedua diawali oleh huruf S untuk mendefinisikan daftar alfabet yang akan digunakan oleh DFA. Pada contoh di atas, DFA tersebut menggunakan 2 alfabet yaitu 0 dan 1.
Baris ketiga diawali oleh huruf I untuk mendefinisikan status mana yang akan menjadi status awal (initial state). Pada contoh di atas q2 didefinisikan sebagai status awal.
Baris keempat diawali oleh huruf F, mendefinisikan status-status mana saja yang akan menjadi status akhir (finish state). Pada contoh di atas, DFA ini akan memiliki 2 status akhir yaitu q1 dan q2.
Semua barus setelah baris keempat, mendefinisikan fungsi transisi pada DFA dengan format tulisan sebagai berikut:
•	Kolom pertama adalah status input dari fungsi transisi
•	Kolom kedua adalah sebuah himpunan yang memiliki anggota sama dengan banyaknya anggota dari alfabet input dari DFA tersebut(didefinisikan pada baris S), dengan anggota-anggotanya adalah status output dari fungsi transisi. Urutan dari anggota berkesuaian dengan urutan anggota dari himpunan alfabet, untuk mendefinisikan alfabet mana yang jadi input untuk status tersebut.
Pada contoh di atas, karena ada 4 status pada DFA tersebut, maka ada 4 baris pendefinisian fungsi transisi, dengan setiap baris terdapat 2 definisi fungsi transisi sesuai banyaknya anggota alfabet.
Penggunaan modul DFA ini adalah dengan langsung memanggilnya lewat terminal dengan perintah: fasim dfaFile inputSTR
dengan “dfaFile” adalah file teks yang berisi definisi DFA dan “inputSTR” adalah sebuah teks yang akan menjadi masukan dari DFA tersebut.
