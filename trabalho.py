import math

# Mapeamento de nomes para símbolos
operadores_validos = {
    "+": "+", "soma": "+",
    "-": "-", "subtração": "-",
    "*": "*", "multiplicação": "*",
    "/": "/", "divisão": "/",
    "^": "^", "potência": "^",
    "√": "√", "raiz": "√",
    "%": "%", "porcentagem": "%",
    "m": "m", "média": "m",
    "i": "i", "inverter": "i"
}

# Função para calcular fatorial
def calcular_fatorial(n):
    if n < 0:
        return None
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

# Função para lógica extra do fatorial
def logica_extra_fatorial(fatorial, a):
    if fatorial > 0:
        resultado = fatorial / 2
    else:
        resultado = fatorial / 3
    soma = int(resultado) + a - 1
    return resultado, soma

# Loop principal do fatorial
def loop_fatorial():
    while True:
        try:
            a = int(input("\nDigite um número inteiro para calcular o fatorial: "))
            fatorial = calcular_fatorial(a)
            if fatorial is None:
                print("Erro: fatorial não definido para números negativos.")
                continue

            print("O resultado do fatorial é:", fatorial)
            resultado, soma = logica_extra_fatorial(fatorial, a)
            print("Resultado após divisão condicional:", resultado)
            print("Resultado final ajustado:", soma)

            if input("Deseja calcular outro fatorial? (s/n): ").lower() != "s":
                break
        except ValueError:
            print("Erro: entrada inválida. Digite um número inteiro.")

# Função para mostrar o menu da calculadora
def mostrar_menu():
    print("\nOperações disponíveis:")
    print(" +  ou soma         → Adição")
    print(" -  ou subtração    → Subtração")
    print(" *  ou multiplicação→ Multiplicação")
    print(" /  ou divisão      → Divisão")
    print(" ^  ou potência     → Potenciação")
    print(" √  ou raiz         → Raiz quadrada")
    print(" %  ou porcentagem  → Porcentagem")
    print(" m  ou média        → Média de vários números")
    print(" i  ou inverter     → Inverter número")

# Função para executar operação da calculadora
def executar_operacao(operador):
    try:
        if operador == "m":
            numeros = input("Digite os números separados por vírgula: ")
            lista = [float(n) for n in numeros.split(",")]
            return sum(lista) / len(lista)
        elif operador == "√":
            num = float(input("Digite o número para raiz quadrada: "))
            return math.sqrt(num) if num >= 0 else "Erro: raiz de número negativo."
        elif operador == "%":
            base = float(input("Digite o valor base: "))
            porcentagem = float(input("Digite a porcentagem (%): "))
            return (base * porcentagem) / 100
        elif operador == "i":
            num = input("Digite um número inteiro para inverter: ")
            if num.lstrip("-").isdigit():
                invertido = num[::-1] if not num.startswith("-") else "-" + num[1:][::-1]
                return f"Número invertido: {invertido}"
            else:
                return "Erro: entrada inválida."
        elif operador in ["+", "-", "*", "/", "^"]:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            match operador:
                case "+":
                    return num1 + num2
                case "-":
                    return num1 - num2
                case "*":
                    return num1 * num2
                case "/":
                    return num1 / num2 if num2 != 0 else "Erro: divisão por zero."
                case "^":
                    return num1 ** num2
        else:
            return "Erro: operação inválida. Por favor, escolha uma das opções disponíveis no menu."
    except ValueError:
        return "Erro: por favor, digite números válidos."

# Loop principal da calculadora com validação de operador
def loop_calculadora():
    while True:
        mostrar_menu()
        entrada = input("Escolha a operação: ").strip().lower()
        while entrada not in operadores_validos:
            print(" Operação inválida. Tente novamente.")
            mostrar_menu()
            entrada = input("Escolha a operação: ").strip().lower()

        operador = operadores_validos[entrada]
        resultado = executar_operacao(operador)
        print("Resultado:", resultado)

        if input("Deseja fazer outra operação? (s/n): ").lower() != "s":
            print("Encerrando a calculadora. Até mais!")
            break

# Menu inicial para escolher o módulo
def menu_inicial():
    print("=== Bem-vindo ao programa! ===")
    while True:
        print("\nEscolha com o que deseja começar:")
        print(" 1 → Calcular Fatorial")
        print(" 2 → Usar Calculadora Interativa")
        print(" 0 → Sair")
        escolha = input("Digite sua opção (1/2/0): ")

        if escolha == "1":
            loop_fatorial()
        elif escolha == "2":
            loop_calculadora()
        elif escolha == "0":
            print("Encerrando o programa. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Execução principal
if __name__ == "__main__":
    menu_inicial()
