"""Calculadora em Python - Projeto 1 (EBAC, Profissão Analista de Dados).

Lê dois números e uma operação, valida as entradas e mostra o resultado.
"""

OPERACOES = {
    "+": ("soma", lambda a, b: a + b),
    "-": ("subtração", lambda a, b: a - b),
    "*": ("multiplicação", lambda a, b: a * b),
    "/": ("divisão", lambda a, b: a / b),
}


def ler_numero(mensagem: str) -> float:
    """Pede um número até o usuário digitar um valor válido (aceita vírgula ou ponto)."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("Valor inválido. Digite um número, por exemplo 10 ou 2,5.")


def ler_operacao() -> str:
    """Pede a operação até o usuário escolher uma das opções disponíveis."""
    opcoes = "  ".join(f"{s} ({nome})" for s, (nome, _) in OPERACOES.items())
    while True:
        op = input(f"Escolha a operação: {opcoes}\nOperação: ").strip()
        if op in OPERACOES:
            return op
        print("Operação inválida. Use +, -, * ou /.")


def calcular(a: float, b: float, op: str) -> float:
    """Executa a operação escolhida. Levanta ZeroDivisionError na divisão por zero."""
    if op == "/" and b == 0:
        raise ZeroDivisionError("divisão por zero não é permitida")
    return OPERACOES[op][1](a, b)


def main() -> None:
    print("=== Calculadora ===")
    num1 = ler_numero("Digite o primeiro número: ")
    num2 = ler_numero("Digite o segundo número: ")
    op = ler_operacao()
    try:
        resultado = calcular(num1, num2, op)
        print(f"Resultado: {num1:g} {op} {num2:g} = {resultado:.2f}")
    except ZeroDivisionError as erro:
        print(f"Erro: {erro}.")


if __name__ == "__main__":
    main()
