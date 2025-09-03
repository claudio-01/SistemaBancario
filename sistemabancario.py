
class ContaBancaria:
    def __init__(self, numero_conta, titular, saldo_inicial=0):
        self.numero_conta = numero_conta
        self.titular = titular
        self.saldo = saldo_inicial
        self.extrato = []
        self.adicionar_extrato(f"Conta criada com saldo inicial: R$ {saldo_inicial:.2f}")
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.adicionar_extrato(f"Depósito: +R$ {valor:.2f}")
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
            return True
        else:
            print("Valor de depósito inválido!")
            return False
    
    def sacar(self, valor):
        if valor > 0:
            if self.saldo >= valor:
                self.saldo -= valor
                self.adicionar_extrato(f"Saque: -R$ {valor:.2f}")
                print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
                return True
            else:
                print("Saldo insuficiente!")
                return False
        else:
            print("Valor de saque inválido!")
            return False
    
    def consultar_saldo(self):
        print(f"Saldo atual: R$ {self.saldo:.2f}")
        return self.saldo
    
    def consultar_extrato(self):
        print(f"\n=== EXTRATO DA CONTA {self.numero_conta} ===")
        print(f"Titular: {self.titular}")
        print("Movimentações:")
        for movimento in self.extrato:
            print(f"  {movimento}")
        print(f"Saldo atual: R$ {self.saldo:.2f}")
        print("=" * 40)
    
    def adicionar_extrato(self, movimento):
        from datetime import datetime
        timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.extrato.append(f"[{timestamp}] {movimento}")

class SistemaBancario:
    def __init__(self):
        self.contas = {}
        self.proximo_numero = 1
    
    def criar_conta(self):
        print("\n=== CRIAR NOVA CONTA ===")
        titular = input("Nome do titular: ")
        saldo_inicial = float(input("Saldo inicial (R$): ") or "0")
        
        numero_conta = self.proximo_numero
        self.proximo_numero += 1
        
        conta = ContaBancaria(numero_conta, titular, saldo_inicial)
        self.contas[numero_conta] = conta
        
        print(f"\nConta criada com sucesso!")
        print(f"Número da conta: {numero_conta}")
        print(f"Titular: {titular}")
        print(f"Saldo inicial: R$ {saldo_inicial:.2f}")
        return conta
    
    def acessar_conta(self):
        try:
            numero = int(input("\nDigite o número da conta: "))
            if numero in self.contas:
                return self.contas[numero]
            else:
                print("Conta não encontrada!")
                return None
        except ValueError:
            print("Número de conta inválido!")
            return None
    
    def menu_conta(self, conta):
        while True:
            print(f"\n=== CONTA {conta.numero_conta} - {conta.titular} ===")
            print("1. Consultar saldo")
            print("2. Realizar depósito")
            print("3. Realizar saque")
            print("4. Consultar extrato")
            print("5. Voltar ao menu principal")
            
            opcao = input("Escolha uma opção: ")
            
            if opcao == "1":
                conta.consultar_saldo()
            
            elif opcao == "2":
                try:
                    valor = float(input("Valor do depósito (R$): "))
                    conta.depositar(valor)
                except ValueError:
                    print("Valor inválido!")
            
            elif opcao == "3":
                try:
                    valor = float(input("Valor do saque (R$): "))
                    conta.sacar(valor)
                except ValueError:
                    print("Valor inválido!")
            
            elif opcao == "4":
                conta.consultar_extrato()
            
            elif opcao == "5":
                break
            
            else:
                print("Opção inválida!")
    
    def menu_principal(self):
        while True:
            print("\n=== SISTEMA BANCÁRIO ===")
            print("1. Criar nova conta")
            print("2. Acessar conta existente")
            print("3. Listar todas as contas")
            print("4. Sair")
            
            opcao = input("Escolha uma opção: ")
            
            if opcao == "1":
                self.criar_conta()
            
            elif opcao == "2":
                conta = self.acessar_conta()
                if conta:
                    self.menu_conta(conta)
            
            elif opcao == "3":
                self.listar_contas()
            
            elif opcao == "4":
                print("Obrigado por usar nosso sistema bancário!")
                break
            
            else:
                print("Opção inválida!")
    
    def listar_contas(self):
        print("\n=== LISTA DE CONTAS ===")
        if not self.contas:
            print("Nenhuma conta cadastrada.")
        else:
            for numero, conta in self.contas.items():
                print(f"Conta {numero}: {conta.titular} - Saldo: R$ {conta.saldo:.2f}")

# Função principal
def main():
    sistema = SistemaBancario()
    
    # Adiciona algumas contas de exemplo
    sistema.contas[1] = ContaBancaria(1, "João Silva", 1000.00)
    sistema.contas[2] = ContaBancaria(2, "Maria Santos", 2500.00)
    sistema.proximo_numero = 3
    
    print("Bem-vindo ao Sistema Bancário!")
    sistema.menu_principal()

if __name__ == "__main__":
    main()