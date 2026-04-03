# =====================================================
# EXERCÍCIO 7 - ÁRVORE DE DIRETÓRIOS (RECURSÃO)
# =====================================================

# ==============================
# NÓ DA ÁRVORE
# ==============================
class DirNode:
    def __init__(self, name, node_type):
        self.name = name
        self.type = node_type  # "dir" ou "file"
        self.children = {}  # nome -> nó


# ==============================
# LISTA ENCADEADA (PATH STACK)
# ==============================
class PathNode:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedPathStack:
    def __init__(self):
        self.head = None

    def push(self, value):
        node = PathNode(value)
        node.next = self.head
        self.head = node

    def pop(self):
        if not self.head:
            return None
        value = self.head.value
        self.head = self.head.next
        return value

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next
        return list(reversed(result))


# ==============================
# DIRECTORY TREE
# ==============================
class DirectoryTree:
    def __init__(self):
        self.root = DirNode("/", "dir")

    def insert(self, path, node_type):
        parts = path.strip("/").split("/")
        current = self.root

        for i, part in enumerate(parts):
            if part not in current.children:
                if i != len(parts) - 1:
                    current.children[part] = DirNode(part, "dir")
                else:
                    current.children[part] = DirNode(part, node_type)

            current = current.children[part]

    def search(self, path):
        parts = path.strip("/").split("/")
        current = self.root

        for part in parts:
            if part not in current.children:
                return None
            current = current.children[part]

        return current

    def delete(self, path):
        parts = path.strip("/").split("/")

        def _delete(node, parts, depth):
            if depth == len(parts):
                if node.children:
                    raise Exception("Diretório não vazio")
                return True

            part = parts[depth]
            if part not in node.children:
                raise Exception("Caminho não encontrado")

            should_delete = _delete(node.children[part], parts, depth + 1)

            if should_delete:
                del node.children[part]
                return len(node.children) == 0

            return False

        _delete(self.root, parts, 0)


# ==============================
# WALK RECURSIVO
# ==============================
def walk(root):
    result = []
    path_stack = LinkedPathStack()

    def _walk(node):
        path_stack.push(node.name)

        if node.type == "file":
            path = "/".join(path_stack.to_list())
            result.append(path)
        else:
            for child in node.children.values():
                _walk(child)

        path_stack.pop()

    _walk(root)
    return result


# ==============================
# TESTES
# ==============================
def run_exercicio7():
    print("\n==============================")
    print("EXERCÍCIO 7 - DIRETÓRIOS")
    print("==============================")

    tree = DirectoryTree()

    # Inserções
    print("\n--- Inserções ---")
    tree.insert("/home/user/file1.txt", "file")
    tree.insert("/home/user/file2.txt", "file")
    tree.insert("/home/user/docs/doc1.txt", "file")
    tree.insert("/var/log/sys.log", "file")
    print("Arquivos inseridos")

    # Busca
    print("\n--- Busca ---")
    node = tree.search("/home/user/file1.txt")
    print("Encontrado:", node.name if node else "Não encontrado")

    # Walk
    print("\n--- Walk ---")
    for path in walk(tree.root):
        print(path)

    # Delete
    print("\n--- Delete ---")
    try:
        tree.delete("/home/user/docs/doc1.txt")
        print("Arquivo removido")

        tree.delete("/home/user")  # deve falhar
    except Exception as e:
        print("Erro:", e)

    print("\n--- Walk após delete ---")
    for path in walk(tree.root):
        print(path)


# ==============================
# EXECUÇÃO
# ==============================
if __name__ == "__main__":
    print("Iniciando exercício 7...")
    run_exercicio7()