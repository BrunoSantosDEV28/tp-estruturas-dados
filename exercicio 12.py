# =====================================================
# EXERCÍCIO 12 - MOTOR DE BUSCA COMPLETO
# =====================================================

import re

# =====================================================
# LISTA ENCADEADA
# =====================================================

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new = Node(value)
        if not self.head:
            self.head = new
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next
        return result


# =====================================================
# HASHTABLE COM ENCADEAMENTO
# =====================================================

class HashNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTableChained:
    def __init__(self, capacity=16):
        self.capacity = capacity
        self.buckets = [None] * capacity

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        index = self._hash(key)
        current = self.buckets[index]

        while current:
            if current.key == key:
                current.value = value
                return
            current = current.next

        node = HashNode(key, value)
        node.next = self.buckets[index]
        self.buckets[index] = node

    def get(self, key):
        index = self._hash(key)
        current = self.buckets[index]

        while current:
            if current.key == key:
                return current.value
            current = current.next

        return None

    def contains(self, key):
        return self.get(key) is not None


# =====================================================
# BST DE TERMOS
# =====================================================

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class TermBST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        def _insert(node, key):
            if not node:
                return BSTNode(key)
            if key < node.key:
                node.left = _insert(node.left, key)
            elif key > node.key:
                node.right = _insert(node.right, key)
            return node

        self.root = _insert(self.root, key)

    def inorder(self):
        result = []

        def _in(node):
            if node:
                _in(node.left)
                result.append(node.key)
                _in(node.right)

        _in(self.root)
        return result


# =====================================================
# STACK
# =====================================================

class Stack:
    def __init__(self):
        self.data = []

    def push(self, x):
        self.data.append(x)

    def pop(self):
        return self.data.pop()

    def peek(self):
        return self.data[-1] if self.data else None

    def empty(self):
        return len(self.data) == 0


# =====================================================
# QUEUE (BFS)
# =====================================================

class Queue:
    def __init__(self):
        self.data = []

    def enqueue(self, x):
        self.data.append(x)

    def dequeue(self):
        return self.data.pop(0)

    def empty(self):
        return len(self.data) == 0


# =====================================================
# TOKENIZAÇÃO
# =====================================================

def tokenize(text):
    return re.findall(r'\w+', text.lower())


# =====================================================
# ENGINE
# =====================================================

class SearchEngine:
    def __init__(self):
        self.index = HashTableChained()
        self.bst = TermBST()
        self.docs = []

    def add_documents(self, docs):
        self.docs = docs

        for doc_id, text in enumerate(docs):
            terms = tokenize(text)

            for pos, term in enumerate(terms):
                if not self.index.contains(term):
                    self.index.put(term, LinkedList())
                    self.bst.insert(term)

                self.index.get(term).append((doc_id, pos))


# =====================================================
# CONSULTA (INFIX → POSTFIX)
# =====================================================

def infix_to_postfix(query):
    prec = {"NOT":3, "AND":2, "OR":1}
    stack = Stack()
    output = []

    tokens = query.split()

    for t in tokens:
        if t not in prec and t not in ("(", ")"):
            output.append(t)
        elif t == "(":
            stack.push(t)
        elif t == ")":
            while stack.peek() != "(":
                output.append(stack.pop())
            stack.pop()
        else:
            while (not stack.empty() and stack.peek() != "(" and
                   prec[t] <= prec[stack.peek()]):
                output.append(stack.pop())
            stack.push(t)

    while not stack.empty():
        output.append(stack.pop())

    return output


def evaluate_postfix(postfix, engine):
    stack = Stack()

    for t in postfix:
        if t not in ("AND", "OR", "NOT"):
            postings = engine.index.get(t)
            docs = set([doc for doc, _ in postings.to_list()]) if postings else set()
            stack.push(docs)

        else:
            if t == "NOT":
                a = stack.pop()
                all_docs = set(range(len(engine.docs)))
                stack.push(all_docs - a)
            else:
                b = stack.pop()
                a = stack.pop()
                if t == "AND":
                    stack.push(a & b)
                else:
                    stack.push(a | b)

    return stack.pop()


# =====================================================
# QUICK SORT (RANQUEAMENTO)
# =====================================================

def quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    left = [x for x in arr[1:] if x[1] > pivot[1]]
    right = [x for x in arr[1:] if x[1] <= pivot[1]]

    return quicksort(left) + [pivot] + quicksort(right)


def rank(engine, doc_ids, terms):
    scores = []

    for doc_id in doc_ids:
        text = engine.docs[doc_id]
        tokens = tokenize(text)

        score = 0
        for t in terms:
            score += tokens.count(t)

        scores.append((doc_id, score))

    return quicksort(scores)


# =====================================================
# SUGESTÃO (DP + MEMO)
# =====================================================

def edit_distance(a, b, memo):
    if (a, b) in memo:
        return memo[(a, b)]

    if not a:
        return len(b)
    if not b:
        return len(a)

    if a[0] == b[0]:
        res = edit_distance(a[1:], b[1:], memo)
    else:
        res = 1 + min(
            edit_distance(a[1:], b, memo),
            edit_distance(a, b[1:], memo),
            edit_distance(a[1:], b[1:], memo)
        )

    memo[(a, b)] = res
    return res


def suggest(engine, term):
    memo = {}
    best = None
    best_dist = float('inf')

    for t in engine.bst.inorder():
        d = edit_distance(term, t, memo)
        if d < best_dist:
            best_dist = d
            best = t

    return best


# =====================================================
# BFS (DIAGNÓSTICO)
# =====================================================

def bfs_levels(root):
    if not root:
        return []

    q = Queue()
    q.enqueue((root, 0))

    levels = {}

    while not q.empty():
        node, lvl = q.dequeue()

        if lvl not in levels:
            levels[lvl] = []

        levels[lvl].append(node.key)

        if node.left:
            q.enqueue((node.left, lvl+1))
        if node.right:
            q.enqueue((node.right, lvl+1))

    return levels


# =====================================================
# EXECUÇÃO
# =====================================================

def run_exercicio12():
    print("\n===== EXERCÍCIO 12 =====")

    docs = [
        "python estrutura dados",
        "algoritmos arvore estrutura",
        "busca ordenacao python",
        "estrutura dados avancado"
    ]

    engine = SearchEngine()
    engine.add_documents(docs)

    query = "python AND estrutura"

    postfix = infix_to_postfix(query)
    result = evaluate_postfix(postfix, engine)

    print("\nConsulta:", query)
    print("Docs:", result)

    ranked = rank(engine, result, query.split())
    print("Ranking:", ranked)

    print("\nSugestão 'pythn':", suggest(engine, "pythn"))

    print("\nBST níveis:", bfs_levels(engine.bst.root))


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":
    run_exercicio12()