def mochila_01_pd(W, pesos, valores, n):
    """
    Resolve o Problema da Mochila 0/1 usando Programação Dinâmica.

    :param W: Capacidade máxima da mochila
    :param pesos: Lista de pesos dos itens
    :param valores: Lista de valores dos itens
    :param n: Número de itens
    :return: O valor máximo que pode ser carregado
    """
    
    # Cria a tabela DP (matriz) com (n+1) linhas e (W+1) colunas.
    # dp[i][j] armazenará o valor máximo usando os primeiros 'i' itens
    # com capacidade 'j'.
    # Usamos n+1 e W+1 para facilitar os índices base 0.
    dp = [[0 for x in range(W + 1)] for y in range(n + 1)]

    # Preenche a tabela DP iterativamente (bottom-up)
    for i in range(1, n + 1):  # interação sobre os itens (de 1 a n)
        for j in range(1, W + 1):  # interação sobre as capacidades (de 1 a W)
            
            # Índices dos arrays (base 0)
            peso_item_atual = pesos[i-1]
            valor_item_atual = valores[i-1]

            # Caso 1: Se o peso do item atual for maior que a capacidade 'j',
            # não podemos incluí-lo. O valor é o mesmo de antes (sem este item).
            if peso_item_atual > j:
                dp[i][j] = dp[i-1][j]
            else:
                # Caso 2: Decidimos entre NÃO levar o item ou LEVAR o item.
                
                # Valor se NÃO levarmos o item i
                valor_sem_item = dp[i-1][j]
                
                # Valor se LEVARMOS o item i
                # (valor do item + valor máximo com o peso restante)
                valor_com_item = valor_item_atual + dp[i-1][j - peso_item_atual]
                
                # Pegamos o máximo dos dois casos
                dp[i][j] = max(valor_sem_item, valor_com_item)

    # O resultado final está na última célula da tabela
    return dp[n][W]

# --- Exemplo de uso (Instância 1) ---
if __name__ == "__main__":
    valores = [60, 100, 120]
    pesos = [1, 2, 3]
    W = 5
    n = len(valores)
    
    valor_maximo = mochila_01_pd(W, pesos, valores, n)
    print(f"Capacidade da Mochila: {W}")
    print(f"Itens (Valor, Peso): {list(zip(valores, pesos))}")
    print(f"Valor máximo que pode ser carregado: {valor_maximo}")
    
    # --- Exemplo de uso (Instância 2) ---
    valores_2 = [60, 100, 120]
    pesos_2 = [10, 20, 30]
    W_2 = 50
    n_2 = len(valores_2)
    
    valor_maximo_2 = mochila_01_pd(W_2, pesos_2, valores_2, n_2)
    print("\n--- Segundo Exemplo ---")
    print(f"Capacidade da Mochila: {W_2}")
    print(f"Itens (Valor, Peso): {list(zip(valores_2, pesos_2))}")
    print(f"Valor máximo que pode ser carregado: {valor_maximo_2}")