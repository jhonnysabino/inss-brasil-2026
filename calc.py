# Tabela de contribuição do INSS para empregado (CLT) — 2026
# Fonte: Portaria Interministerial MPS/MF nº 13/2026 (mesmas faixas do site Moedux).
# Salário de contribuição, alíquota e contribuição por faixa (progressiva).

faixas = [
    (1621.00, 0.075),
    (2902.84, 0.09),
    (4354.27, 0.12),
    (8475.55, 0.14),
]
teto = 8475.55
contribuicao_maxima = 988.09

def contribuicao_inss(salario):
    total = 0.0
    anterior = 0.0
    for ate, aliq in faixas:
        if salario <= anterior:
            break
        base = min(salario, ate)
        total += (base - anterior) * aliq
        anterior = ate
    return min(total, contribuicao_maxima)

# Gera a tabela por faixa de salário bruto (mesmos 28 pontos do repo de salário líquido)
rows = []
for v in range(1500, 15500, 500):
    c = contribuicao_inss(v)
    aliq_efetiva = (c / v * 100) if v > 0 else 0
    rows.append((v, c, aliq_efetiva))

