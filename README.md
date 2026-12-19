# Projeto 1: Calculadora em Python e em Bash

Primeiro projeto da **Profissão Analista de Dados (EBAC)**. O repositório traz a mesma calculadora em duas versões:

| Arquivo | O que é |
|---|---|
| `calculadora.py` | Calculadora em Python, com validação das entradas |
| `calculadora.sh` | Script executável em Bash, criado no módulo de Linux |

## Como executar o arquivo `.sh`

Em um terminal Linux, macOS ou WSL, dentro da pasta do repositório:

```bash
chmod +x calculadora.sh   # dá permissão de execução (só na primeira vez)
./calculadora.sh          # executa o script
```

O script pede dois números e a operação (`+`, `-`, `*` ou `/`) e mostra o resultado. Ele usa o `bc` para fazer as contas com casas decimais. Se o `bc` não estiver instalado, rode `sudo apt install bc`. Na divisão por zero, o script mostra uma mensagem de erro e encerra.

## Como executar o código Python

```bash
python3 calculadora.py
```

## Explicação do código Python

- **`OPERACOES`**: dicionário que liga cada símbolo (`+`, `-`, `*`, `/`) ao nome da operação e a uma função `lambda` que faz a conta. Para incluir uma operação nova, basta acrescentar uma linha.
- **`ler_numero()`**: pede um número até a entrada ser válida. Aceita vírgula ou ponto como separador decimal e usa `try/except ValueError` para não travar quando o usuário digita texto.
- **`ler_operacao()`**: mostra as opções disponíveis e repete a pergunta até receber uma operação válida.
- **`calcular()`**: executa a operação escolhida. Antes de dividir, verifica se o divisor é zero e, nesse caso, levanta um `ZeroDivisionError`.
- **`main()`**: organiza o fluxo (ler os números, ler a operação, calcular e mostrar o resultado com 2 casas decimais) e trata o erro de divisão por zero com uma mensagem amigável.
- **`if __name__ == "__main__":`**: garante que `main()` só roda quando o arquivo é executado diretamente, e não quando ele é importado por outro script.

### Exemplo de uso
```
=== Calculadora ===
Digite o primeiro número: 10
Digite o segundo número: 4
Escolha a operação: + (soma)  - (subtração)  * (multiplicação)  / (divisão)
Operação: /
Resultado: 10 / 4 = 2.50
```
