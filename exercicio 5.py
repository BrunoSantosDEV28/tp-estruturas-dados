# =====================================================
# EXERCÍCIO 5 - PILHA, FILA E ÁRVORE DE EXPRESSÃO
# =====================================================

# ==============================
# EXCEÇÕES
# ==============================
class StackOverflow(Exception):
    pass

class StackUnderflow(Exception):
    pass

class QueueOverflow(Exception):
    pass

class QueueUnderflow(Exception):
    pass


# ==============================
# STACK (ARRAY FIXO)
# ==============================
class Stack:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.top = -1

    def push(self, value):
        if self.top == self.capacity - 1:
            raise StackOverflow("Stack cheia")
        
        self.top += 1
        self.data[self.top] = value

    def pop(self):
        if self.top == -1:
            raise StackUnderflow("Stack vazia")
        
        value = self.data[self.top]
        self.top -= 1
        return value

    def peek(self):
        if self.top == -1:
            raise StackUnderflow("Stack vazia")
        return self.data[self.top]

    def is_empty(self):
        return self.top == -1


# ==============================
# QUEUE (CIRCULAR)
# ==============================
class Queue:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.rear = 0
        self.size = 0

    def enqueue(self, value):
        if self.size == self.capacity:
            raise QueueOverflow("Fila cheia")

        self.data[self.rear] = value
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise QueueUnderflow("Fila vazia")

        value = self.data[self.front]
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return value

    def is_empty(self):
        return self.size == 0


# ==============================
# ÁRVORE DE EXPRESSÃO
# ==============================
class ExprNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def is_operator(c):
    return c in ['+', '-', '*', '/']


# ==============================
# CONSTRUIR ÁRVORE (PÓS-FIXA)
# ==============================
def build_expression_tree(postfix):
    tokens = postfix.split()
    stack = Stack(len(tokens))

    for token in tokens:
        if not is_operator(token):
            node = ExprNode(float(token))
            stack.push(node)
        else:
            try:
                right = stack.pop()
                left = stack.pop()
            except:
                raise Exception("Expressão inválida: operandos insuficientes")

            node = ExprNode(token)
            node.left = left
            node.right = right
            stack.push(node)

    if stack.top != 0:
        raise Exception("Expressão inválida: sobram operandos")

    return stack.pop()


# ==============================
# AVALIAÇÃO RECURSIVA
# ==============================
def evaluate_recursive(node):
    if not node:
        return 0

    if not is_operator(str(node.value)):
        return node.value

    left = evaluate_recursive(node.left)
    right = evaluate_recursive(node.right)

    if node.value == '+':
        return left + right
    elif node.value == '-':
        return left - right
    elif node.value == '*':
        return left * right
    elif node.value == '/':
        if right == 0:
            raise ZeroDivisionError("Divisão por zero")
        return left / right


# ==============================
# AVALIAÇÃO ITERATIVA
# ==============================
def evaluate_iterative(root):
    stack = []
    result_stack = []
    last_visited = None
    current = root

    while stack or current:
        if current:
            stack.append(current)
            current = current.left
        else:
            peek = stack[-1]

            if peek.right and last_visited != peek.right:
                current = peek.right
            else:
                stack.pop()

                if not is_operator(str(peek.value)):
                    result_stack.append(peek.value)
                else:
                    b = result_stack.pop()
                    a = result_stack.pop()

                    if peek.value == '+':
                        result_stack.append(a + b)
                    elif peek.value == '-':
                        result_stack.append(a - b)
                    elif peek.value == '*':
                        result_stack.append(a * b)
                    elif peek.value == '/':
                        if b == 0:
                            raise ZeroDivisionError("Divisão por zero")
                        result_stack.append(a / b)

                last_visited = peek

    return result_stack[0]


# ==============================
# TESTES
# ==============================
def run_exercicio5():
    print("\n==============================")
    print("EXERCÍCIO 5 - PILHA E FILA")
    print("==============================")

    # STACK
    print("\n--- STACK ---")
    s = Stack(3)
    try:
        s.push(1)
        s.push(2)
        s.push(3)
        print("Stack OK")
    except Exception as e:
        print(e)

    try:
        print("Pop:", s.pop())
        print("Pop:", s.pop())
        print("Pop:", s.pop())
    except Exception as e:
        print(e)

    # QUEUE
    print("\n--- QUEUE ---")
    q = Queue(3)
    try:
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        print("Queue OK")
    except Exception as e:
        print(e)

    try:
        print("Dequeue:", q.dequeue())
        print("Dequeue:", q.dequeue())
        print("Dequeue:", q.dequeue())
    except Exception as e:
        print(e)

    # EXPRESSÃO
    print("\n--- ÁRVORE DE EXPRESSÃO ---")
    postfix = "3 4 + 2 * 7 /"

    try:
        tree = build_expression_tree(postfix)

        rec = evaluate_recursive(tree)
        it = evaluate_iterative(tree)

        print("Expressão:", postfix)
        print("Resultado recursivo:", rec)
        print("Resultado iterativo:", it)

    except Exception as e:
        print(e)


# ==============================
# EXECUÇÃO
# ==============================
if __name__ == "__main__":
    print("Iniciando exercício 5...")
    run_exercicio5()