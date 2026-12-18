# LAPORAN PRAKTIKUM 11
## Implementasi Graph(Graf)

### IDENTITAS MAHASISWA
- NAMA          : FAIZATUR ROHMAH
- NIM           : 250403010057
- MATA KULIAH   : STRUKTUR DATA
- KELAS B

### Analisis 1 - Adjacency Matrix
Pada graf tak berarah, matriks memiliki pola simetris terhadap diagonal utama. Hal ini karena hubungan antara dua simpul berlaku dua arah. Jika matrix[0][1] bernilai 1, maka matrix[1][0] juga bernilai 1. Pada graf berarah, pola tersebut tidak harus simetris karena hubungan hanya mengikuti arah yang ditentukan

### Analisis 2 - BFS dan Visited Set
visited.add(neighbor) harus dilakukan saat simpul dimasukkan ke antrean agar simpul tersebut langsung ditandai sudah dikunjungi. Jika penandaan dilakukan saat dequeue, simpul yang sama bisa dimasukkan berkali-kali ke antrean sehingga proses menjadi tidak efisien.

### Analisis 3 - BFS dan DFS
BFS menjamin jalur terpendek berdasarkan jumlah sisi karena BFS menelusuri graf  berdasarkan tingkat kedekatan. Jadi, jalur dengan jumlah sisi paling sedikit ditemukan terlebih dahulu. DFS tidak menjamin hal tersebut karena DFS menulusuri satu jalur sedalam mungkin sebelum mencoba jalur lainnya.

### Kesimpulan 
Berdasarkan praktikum ini, Graph dapat dipresentasikan menggunakan Adjacency Matrix dan Adjacency List. Algoritma BFS dan DFS dapat digunakan untuk menulusuri simpul pada graf. Selain itu, BFS juga dapat digunakan untuk mencari jalur terpendek berdasarkan jumlah sisi pada graf tidak berbobot, sedangkan deteksi siklus dapat digunakan untuk mengetahui apakah suatu graf memiliki siklus.

--- 

### DOKUMENTASI HASIL PRAKTIKUM

#### 1. Hasil Adjacency Matrix
![Adjacency Matrix](screenshots/adjacency_matrix.png)

#### 2. Hasil BFS dan DFS
![BFS dan DFS](screenshots/bfs_dfs.png)

### 3. Hasil Deteksi  Siklus dan Shortest Path
![Cycle Detection dan Shortest Path](screenshots/cycle_shortest_path.png)

#### 4. Hasil Unit Testing
![Unit Testing](screenshots/hasil_test_praktikum.png)