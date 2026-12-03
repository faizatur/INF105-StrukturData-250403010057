from custom_queue import LinkedQueue

class TreeNode :
    """Representasi simpul tunggal pada Binary Tree."""
    def __init__ (self, data) : 
        self.data = data
        self.left = None 
        self.right = None 

class BinaryTree :
    """Implementasi Binary Tree Kustom dari Nol."""
    def __init__ (self, root_data = None) :
        self.root = TreeNode (root_data) if root_data is not None else None

    # --- LENGKAPI 3 METODE ANALISIS PROPERTI DI BAWAH INI ---
    def get_height (self, node): 
        """Menghitung tinggi pohon berdasarkan jumlah edge (garis) terpanjang. Catatan : Pohon kosong memiliki tinggi -1; pohon hanya root memiliki tinggi 0."""
        if node is None :
            return -1 
        left_height = self.get_height (node.left)
        right_height = self.get_height (node.right)
        return 1 + max (left_height, right_height)

    def count_nodes (self, node) :
        """Menghitung jumlah total simpul (node) dalam pohon."""
        if node is None : 
            return 0
        return 1 + self.count_nodes (node.left) + self.count_nodes (node.right)

    def count_leaves (self, node) :
        """Menghitung jumlah simpul daun (leaf node tanpa anak)."""
        if node is None :
            return 0 
        if node.left is None and node.right is None :
            return 1
        return self.count_leaves (node.left) + self.count_leaves (node.right)

    def preorder_traversal (self, node, result=None) :
        """Penelusuran NLR (Node -> Left -> Right)."""
        if result is None :
                result = []
        if node is not None :
                result.append (node.data)
                self.preorder_traversal (node.left, result)
                self.preorder_traversal (node.right, result)
        return result

    def inorder_traversal (self, node, result=None) :
        """Penelusuran LNR (Left -> Node -> Right)."""
        if result is None :
            result = [] 
        if node is not None :
            self.inorder_traversal (node.left, result)
            result.append (node.data)
            self.inorder_traversal (node.right, result)
        return result

    def postorder_traversal (self, node, result=None) :
        """Penelusuran LRN (Left -> Right -> Node)."""
        if result is None :
            result = []
        if node is not None :
            self.postorder_traversal (node.left, result) 
            self.postorder_traversal (node.right, result)
            result.append (node.data)
        return result

    def bfs_traversal(self, node):
        result = []

        if node is None:
            return result

        queue = LinkedQueue()
        queue.enqueue(node)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result

    def level_order_traversal (self) :
        """Penulusuran BFS (Level demi level) menggunakan LinkedQueue kustom."""
        if self.root is None :
            return []

        result = []
        queue = LinkedQueue ()
        queue.enqueue (self.root)

        while not queue.is_empty () :
            current = queue.dequeue ()
            result.append (current.data)

            if current.left is not None :
                queue.enqueue (current.left)
            if current.right is not None :
                queue.enqueue (current.right)

        return result

def build_tree_from_traversal (preorder_list, inorder_list) :
        """Merekonstruksi Binary Tree dari urutan Pre-Order dan In-Order."""
        if not preorder_list or not inorder_list :
            return None

        # Elemen pertama Pre-Order selalu merupakan Root
        root_val = preorder_list[0]
        root = TreeNode (root_val)

        # Temukan indeks Root pada In-Order untuk membagi Subtree Kiri & Kanan
        mid_idx = inorder_list.index (root_val)

        # Rekursi untuk membangun Subtree Kiri dan Subtree Kanan
        root.left = build_tree_from_traversal (
            preorder_list [1 : mid_idx + 1],
            inorder_list [: mid_idx]
        )
        root.right = build_tree_from_traversal (
            preorder_list [mid_idx + 1 :],
            inorder_list [mid_idx + 1 :]
        )
        return root 

if __name__ == "__main__" :

    tree = BinaryTree('A')

    tree.root.left = TreeNode ('B')
    tree.root.right = TreeNode ('C')

    tree.root.left.left = TreeNode ('D')
    tree.root.left.right = TreeNode ('E')

    tree.root.right.right = TreeNode ('F')

    print("Tinggi Pohon:", tree.get_height(tree.root))
    print("Jumlah Simpul:", tree.count_nodes(tree.root))
    print("Jumlah Daun:", tree.count_leaves(tree.root))

    print("Pre-Order:", tree.preorder_traversal(tree.root))
    print("In-Order:", tree.inorder_traversal(tree.root))
    print("Post-Order:", tree.postorder_traversal(tree.root))

if __name__ == "__main__" :

    print ("BFS :", tree.bfs_traversal(tree.root))

    preorder_list = ['A', 'B', 'D', 'E', 'C', 'F']
    inorder_list = ['D', 'B', 'E', 'A', 'C', 'F']

    new_root = build_tree_from_traversal(preorder_list, inorder_list)

    new_tree = BinaryTree()
    new_tree.root = new_root

    print ("Postorder hasil rekonstruksi : ",
           new_tree.postorder_traversal(new_tree.root))