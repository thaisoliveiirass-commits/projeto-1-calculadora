#!/bin/bash
# Calculadora simples em Bash - Exercício módulo 2 (Linux)

echo "=== Calculadora ==="
read -p "Digite o primeiro número: " num1
read -p "Digite o segundo número: " num2
echo "Escolha a operação: + (soma)  - (subtração)  * (multiplicação)  / (divisão)"
read -p "Operação: " op

case "$op" in
  "+") resultado=$(echo "$num1 + $num2" | bc -l) ;;
  "-") resultado=$(echo "$num1 - $num2" | bc -l) ;;
  "*") resultado=$(echo "$num1 * $num2" | bc -l) ;;
  "/")
    if [ "$num2" = "0" ]; then
      echo "Erro: divisão por zero não é permitida."
      exit 1
    fi
    resultado=$(echo "scale=2; $num1 / $num2" | bc -l) ;;
  *)
    echo "Operação inválida."
    exit 1 ;;
esac

echo "Resultado: $num1 $op $num2 = $resultado"
