# 🎒 O Problema da Mochila 0/1 (Knapsack Problem)

## 🎓 Introdução

Este projeto foi desenvolvido para a disciplina de **Projeto e Análise de Algoritmos (PAA)** e consiste em uma implementação em Python para solucionar o clássico **Problema da Mochila 0/1**. O algoritmo utiliza a técnica de **Programação Dinâmica** para encontrar a solução ótima, demonstrando como resolver problemas de otimização combinatória classificados como NP-Completos de forma eficiente (tempo pseudo-polinomial).

- **Tema:** O Problema da Mochila: Otimização e Programação Dinâmica
- **Professor:** Leonardo Nogueira Matos
- **Equipe:**
  - Almeida Ítalo Mattos Santos
  - Marcos Vinícius de Santana Santos
  - Victor Caetano Menezes

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Começando](#-começando)
  - [Pré-requisitos](#-pré-requisitos)
  - [Instalação](#-instalação)
- [Como Utilizar](#️-como-utilizar)
- [Como Testar](#-como-testar)
- [O Algoritmo: Programação Dinâmica](#-o-algoritmo-programação-dinâmica)
- [Apresentação em Vídeo](#-apresentação-em-vídeo)
- [Equipe](#-equipe)

---

## 💡 Sobre o Projeto

O Problema da Mochila 0/1 (0/1 Knapsack Problem) propõe o seguinte desafio: dado um conjunto de itens, cada um com um peso e um valor, determine quais itens incluir em uma mochila de capacidade limitada de modo que o valor total seja o maior possível e o peso total não ultrapasse o limite.

A restrição **"0/1"** implica que não podemos fracionar itens: ou levamos o item inteiro (1) ou não levamos (0). Embora seja um problema **NP-Completo**, nossa implementação utiliza Programação Dinâmica para resolvê-lo em tempo $O(n \cdot W)$, onde $n$ é o número de itens e $W$ é a capacidade da mochila.

---

## ✨ Funcionalidades

- **Solução Ótima:** Garante encontrar o valor máximo possível (ao contrário de algoritmos gulosos).
- **Recuperação de Itens:** Além do valor, o algoritmo identifica exatamente quais itens foram escolhidos (Backtracking na tabela).
- **Programação Dinâmica:** Implementação didática utilizando matriz de memorização.
- **Fácil de Usar:** Um único script Python que pode ser executado diretamente.
- **Comparativo:** O código inclui exemplos que demonstram onde a estratégia gulosa falha.

---

## 🚀 Começando

Siga estas instruções para obter uma cópia do projeto e executá-lo em sua máquina local.

### ✅ Pré-requisitos

O único requisito para executar este projeto é ter o **Python 3** instalado.

- Para verificar se você tem o Python instalado, abra o terminal e digite:
  ```sh
  python3 --version

 ---

 ### 💻 Instalação

1.  Clone o repositório para a sua máquina local (ou baixe os arquivos).

    ```sh
    git clone https://github.com/viniciuswt/Seminario-II---PAA
    ```
2.  Navegue até a pasta do projeto.
    ```sh
    cd Seminario-II---PAA
    ```

---

## ▶️ Como Utilizar

Para executar o programa com os exemplos didáticos fornecidos no código, basta rodar o seguinte comando no seu terminal:
```sh
python3 mochila.py
```

A saída esperada para o exemplo padrão será semelhante a:

```
============================================================
TESTE: Exemplo Didático do Slide
============================================================
Capacidade da Mochila (W): 5
Itens disponíveis:
  - Item 1: Valor = 60, Peso = 1
  - Item 2: Valor = 100, Peso = 2
  - Item 3: Valor = 120, Peso = 3

>>> RESULTADO OBTIDO:
Valor Máximo Possível: 220
Itens Escolhidos: [2, 3]
```

---

## 🧪 Como Testar

O algoritmo foi projetado para ser facilmente editável. Você pode alterar o arquivo mochila.py para testar diferentes instâncias ou contra-exemplos.

Testando um Novo Cenário

Para verificar como o programa se comporta com outros dados, vá até o final do arquivo `mochila.py`, no bloco `if __name__ == "__main__"`:, e adicione ou modifique os valores:

1. Abra o arquivo `mochila.py`.

2. Defina uma nova capacidade, pesos e valores:
```
# Exemplo de teste personalizado
W_novo = 10
valores_novo = [10, 40, 30, 50]
pesos_novo = [5, 4, 6, 3]

imprimir_resultado("Meu Teste Personalizado", W_novo, pesos_novo, valores_novo)
```

3. Execute o script novamente para ver a solução ótima calculada pela tabela de Programação Dinâmica.

---

### 🤖 O Algoritmo: Programação Dinâmica

A estratégia utilizada baseia-se na construção de uma tabela para evitar recálculos (memoization). O processo segue três conceitos principais:

1.  **Subestrutura Ótima**: O problema maior é dividido em subproblemas: "Qual o melhor valor para os primeiros `i` itens com capacidade `w`?".

2. **Relação de Recorrência**: Para cada item, decidimos o máximo entre duas opções:

-  Não levar o item: Mantemos o valor obtido com os itens anteriores.

- Levar o item: Somamos o valor do item atual ao melhor valor possível com o espaço restante.

3. **Construção Bottom-Up**: Preenchemos uma tabela `dp[n][W]` iterativamente. A solução final encontra-se na última célula da tabela.

---

## 🎥 Apresentação em Vídeo

A apresentação completa do projeto, explicando a teoria da NP-Completude aplicada à Mochila e demonstrando a execução do código, está disponível em nosso canal no YouTube.

[![Assista a Apresentação no YouTube](https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=xbDcQ-tJtjo)

---


## 👥 Equipe

| Integrantes                         |
| ----------------------------------- |
| Almeida Ítalo Mattos Santos         |
| Marcos Vinícius de Santana Santos   |
| Victor Caetano Menezes              |

---