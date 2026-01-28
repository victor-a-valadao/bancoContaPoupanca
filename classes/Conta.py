class Conta:
    def __init__(self, cliente, numero, saldo):
        self.cliente = cliente
        self.numero = numero
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if self.saldo < valor:
            return False
        else:
            self.saldo -= valor
            return True

    def transfere_valor(self, conta_destino, valor):
        if self.saldo < valor:
            return "Saldo insuficiente"
        else:
            conta_destino.depositar(valor)
            self.saldo -= valor
        return "Transferência Realizada"

    def gerar_saldo(self):
        print(f'número: {self.numero} \n saldo: {self.saldo}')