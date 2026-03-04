# 2. Função de Tratamento de Dados
def limpar_vendas(lista_bruta):
    vendas_validas = []
    for venda in lista_bruta:
        if 0 < venda < 10000:
            vendas_validas.append(venda)
    return vendas_validas

# 3. Função de Processamento Estatístico
def analisar_dados(lista_limpa):
    if not lista_limpa:
        return (0.0, 0.0)
    total = sum(lista_limpa)
    media = total / len(lista_limpa)
    return (total, media)  # Retorno obrigatório em Tupla

# 4. Função de Classificação de Performance
def definir_status(media):
    if media > 5000:
        return "Alta Performance"
    elif 2000 <= media <= 5000:
        return "Performance Estável"
    else:
        return "Performance Crítica"

# --- 1. Identificação e Coleta ---
filial = input("Digite o nome da Filial: ")
vendas_coletadas = []

print("Insira os valores de vendas (Digite 0 para encerrar):")
while True:
    try:
        valor = float(input("Valor da venda: R$ "))
        if valor == 0:
            break
        vendas_coletadas.append(valor)
    except ValueError:
        print("Erro: Digite um valor numérico válido.")

# Execução do Processamento
dados_filtrados = limpar_vendas(vendas_coletadas)
faturamento_total, media_vendas = analisar_dados(dados_filtrados)
status = definir_status(media_vendas)

# --- 5. Relatório de Saída (Exibição) ---
print("\n" + "="*40)
print(f"RELATÓRIO DE DESEMPENHO: {filial.upper()}")
print(f"STATUS: {status}")
print("="*40)
print(f"Faturamento Total: R$ {faturamento_total:,.2f}")
print(f"Média das Vendas:  R$ {media_vendas:,.2f}")
print("-"*40)
print("LISTAGEM DE VENDAS VÁLIDAS:")

if dados_filtrados:
    for i, venda in enumerate(dados_filtrados, 1):
        print(f"{i}. R$ {venda:,.2f}")
else:
    print("Nenhuma venda válida registrada.")
print("="*40)