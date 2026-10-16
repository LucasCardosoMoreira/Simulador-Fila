from js import document


class Fila:
    def __init__(self):
        self.itens = []

    def enfileirar(self, item):
        self.itens.append(item)

    def desenfileirar(self):
        if not self.esta_vazia():
            return self.itens.pop(0)
        return None

    def esta_vazia(self):
        return len(self.itens) == 0

    def listar(self):
        return list(self.itens)


fila_preferencial = Fila()
fila_normal = Fila()

seq_pref = 1
seq_norm = 1
senha_atual = None


def atualizar_tela():
    preferenciais = fila_preferencial.listar()
    normais = fila_normal.listar()

    if preferenciais:
        document.getElementById("espera-pref").innerText = " -> ".join(preferenciais)
    else:
        document.getElementById("espera-pref").innerText = "Vazia"

    if normais:
        document.getElementById("espera-norm").innerText = " -> ".join(normais)
    else:
        document.getElementById("espera-norm").innerText = "Vazia"

    if senha_atual is not None:
        document.getElementById("display-senha").innerText = senha_atual
        document.getElementById("status-atendimento").innerText = "Atendimento em andamento."
    else:
        document.getElementById("display-senha").innerText = "---"
        document.getElementById("status-atendimento").innerText = "Guichê livre."


def emitir_preferencial(event):
    global seq_pref

    senha = f"P-{seq_pref:03d}"
    seq_pref += 1
    fila_preferencial.enfileirar(senha)
    atualizar_tela()


def emitir_normal(event):
    global seq_norm

    senha = f"N-{seq_norm:03d}"
    seq_norm += 1
    fila_normal.enfileirar(senha)
    atualizar_tela()


def chamar_preferencial(event):
    global senha_atual

    if senha_atual is not None:
        document.getElementById("status-atendimento").innerText = "Encerre o atendimento atual antes de chamar outra senha."
        return

    senha = fila_preferencial.desenfileirar()
    if senha is not None:
        senha_atual = senha
        atualizar_tela()
    else:
        document.getElementById("status-atendimento").innerText = "A fila preferencial está vazia."


def chamar_normal(event):
    global senha_atual

    if senha_atual is not None:
        document.getElementById("status-atendimento").innerText = "Encerre o atendimento atual antes de chamar outra senha."
        return

    senha = fila_normal.desenfileirar()
    if senha is not None:
        senha_atual = senha
        atualizar_tela()
    else:
        document.getElementById("status-atendimento").innerText = "A fila normal está vazia."


def encerrar_atendimento(event):
    global senha_atual

    if senha_atual is None:
        document.getElementById("status-atendimento").innerText = "Não há atendimento em andamento."
        return

    senha_atual = None
    atualizar_tela()
