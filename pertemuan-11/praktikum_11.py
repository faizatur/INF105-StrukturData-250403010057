from custom_queue import LinkedQueue


class GraphMatrix :
    """Representasi Graf menggunakan Adjacency Matrix (Array 2D)."""
    def __init__ (self, num_vertices, directed=False) :
        self.num_vertices = num_vertices
        self.directed = directed 
        # Inisialisasi matrikx V x V bernilai 0  
        self.matrix = [[0 for _ in range (num_vertices)] for _ in range (num_vertices)]

    def add_edge (self, u, v, weight=1) :
        """Menambahkan sisi antara simpul u dan v."""
        self._validate_vertex (u)
        self._validate_vertex (v)
        self.matrix [u] [v] = weight
        if not self.directed :
            self.matrix [v] [u] = weight

    def remove_edge (self, u, v) :
        """Menghapus sisi antara simpul u dan v."""
        self._validate_vertex (u)
        self._validate_vertex (v)
        self.matrix [u] [v] = 0
        if not self.directed :
            self.matrix [v] [u] = 0 

    def is_adjacent (self, u, v) :
        """Memeriksa koneksi lenagsung u ke v dalam waktu O(1)."""
        self._validate_vertex (u)
        self._validate_vertex (v)
        return self.matrix [u] [v] != 0

    def _validate_vertex (self, v) :
        if not 0 <= v < self.num_vertices :
            raise IndexError (f"Indeks simpul (v) di luar jangkauan (0..{self.num_vertices - 1})!")

    def display (self) :
        """Menampilkan isi Adjacency Matrix ke terminal."""
        for row in self.matrix :
            print (" ".join(f"{val:2d}" for val in row))


class GraphList :
    """Representasi Graf menggunakan Adjacency List (Hemat Memori O (V + E))."""
    def __init__ (self, directed=False) :
        self.adj_list = {}
        self.directed = directed

    def add_vertex (self, vertex) :
        """Menambahkan simpul baru ke dalam graf."""
        if vertex not in self.adj_list :
            self.adj_list[vertex] = []

    def add_edge (self, u, v) :
        """Menambahkan sisi dari simpul u ke v."""
        self.add_vertex (u)
        self.add_vertex (v)
        if v not in self.adj_list [u] :
            self.adj_list[u].append (v)
        if not self.directed and u not in self.adj_list[v] :
            self.adj_list[v].append(u)

    def bfs (self, start_vertex) :
        """Breadth-First Search menggunakan LinkedQueue kustom."""
        if start_vertex not in self.adj_list:
            raise ValueError (f"Simpul awal '{start_vertex}' tidak ditemukan!")

        visited = set ()
        queue = LinkedQueue ()
        result = []

        visited.add (start_vertex)
        queue.enqueue (start_vertex)

        while not queue.is_empty() :
            current = queue.dequeue ()
            result.append(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited :
                    visited.add(neighbor)
                    queue.enqueue(neighbor)

        return result

    def dfs (self, start_vertex):
        """Depth-First Search menggunakan rekursi dan visited set."""
        if start_vertex not in self.adj_list :
            raise ValueError (f"Simpul awal '{start_vertex}' tidak ditemukan!")

        visited = set()
        result = []
        self._dfs_recursive(start_vertex, visited, result)

        return result

    def _dfs_recursive (self, current, visited, result) :
        visited.add(current)
        result.append(current)

        for neighbor in self.adj_list[current]:
            if neighbor not in visited :
                self._dfs_recursive (neighbor, visited, result)

    def has_cycle_undirected (self) : 
        """Mendeteksi apakah terdapat siklus pada Undirected Graph menggunkan DFS."""
        visited = set () 

        def _dfs_cycle (current, parent):
            visited.add (current)
            for neighbor in self.adj_list [current]:
                if neighbor not in visited :
                    if _dfs_cycle(neighbor, current):
                        return True
                elif neighbor != parent:
                # Ditemukan tetangga yang sudah dikunjungi dan bukan parent langsung!
                    return True
            return False

        for vertex in self.adj_list :
            if vertex not in visited :
                if _dfs_cycle (vertex, None) :
                    return True
        return False

    def shortest_path_bfs (self, start, goal):
        """Mencari jalur dengan jumlah langkah (hop) terpendek menggunakan BFS."""
        if start not in self.adj_list or goal not in self.adj_list :
            return None 

        visited =  {start}
        queue = LinkedQueue()
        queue.enqueue([start]) # Simpan riwayat jalur (path list) di dalam antrean

        while not queue.is_empty():
            path = queue.dequeue()
            current = path[-1]

            if current == goal:
                return path

            for neighbor in self.adj_list[current]:
                if neighbor not in visited :
                    visited.add(neighbor)
                    new_path = list(path)
                    new_path.append (neighbor)
                    queue.enqueue (new_path)

        return None # Tidak ada jalur yang menghubungkan start dan goal

if __name__ == "__main__":
    # Membuat graf dengan 5 simpul
    graph = GraphMatrix (5, directed=False)

    # Menambahkan hubungan antar simpul
    graph.add_edge (0, 1)
    graph.add_edge (0, 2)
    graph.add_edge (1, 3)
    graph.add_edge (2, 3)
    graph.add_edge (3, 4) 

    print ("===== ADJACENCY MATRIX =====")
    graph.display()

    # Membuat graf kota di Jawa Timur
    graph = GraphList (directed=False)
    
    # Menghubungkan antar kota
    graph.add_edge ("Malang", "Surabaya")
    graph.add_edge ("Malang", "Blitar")
    graph.add_edge ("Surabaya", "Gresik")
    graph.add_edge ("Surabaya", "Mojokerto")
    graph.add_edge ("Blitar", "Kediri")
    graph.add_edge ("Mojokerto", "Kediri")
    
    # Menampilkan hasil BFS
    print ("\n===== HASIL BFS =====")
    print (graph.bfs("Malang"))
    
    # Menampilkan hasil DFS
    print ("\n===== HASIL DFS =====")
    print (graph.dfs("Malang"))


    # Menguji deteksi siklus
    print ("\n=== DETEKSI SIKLUS ===")
    print (graph.has_cycle_undirected())

    # Menguji jalur terpendek
    print ("\n=== SHORTEST PATH ===")
    print (graph.shortest_path_bfs("Malang", "Kediri"))