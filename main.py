import pandas as pd
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from datetime import datetime
import os

# Criar pastas de saída se não existirem
os.makedirs("outputs", exist_ok=True)

# === 1. Ler os dados ===
df = pd.read_excel("data/vendas.xlsx")

# Calcular coluna de valor total
df["Valor Total"] = df["Quantidade"] * df["Preço Unitário"]

# === 2. Explorar os dados ===
print("\nPrimeiras linhas da base:\n", df.head())
print("\nResumo estatístico:\n", df.describe())

# === 3. Criar métricas básicas ===
total_vendas = df["Valor Total"].sum()
vendas_por_mes = df.groupby(df["Data"].dt.to_period("M"))["Valor Total"].sum()
produto_top = df.groupby("Produto")["Valor Total"].sum().idxmax()

print(f"\n💰 Total de Vendas: R$ {total_vendas:,.2f}")
print(f"🏆 Produto mais vendido em valor: {produto_top}")

# === 4. Gerar gráfico de vendas por mês ===
plt.figure(figsize=(6,4))
vendas_por_mes.plot(kind="bar", color="skyblue")
plt.title("Vendas por Mês")
plt.ylabel("Valor (R$)")
plt.tight_layout()
plt.savefig("outputs/vendas_por_mes.png")  # salvar gráfico
plt.close()

# === 5. Exportar planilha organizada ===
df.to_excel("outputs/resumo.xlsx", index=False)
print("📊 Planilha resumo salva em outputs/resumo.xlsx")

# === 6. Gerar relatório PDF ===
pdf_path = "outputs/relatorio.pdf"
c = canvas.Canvas(pdf_path)
c.setFont("Helvetica-Bold", 14)
c.drawString(50, 800, "Relatório de Vendas Automático")

c.setFont("Helvetica", 12)
c.drawString(50, 770, f"Data de geração: {datetime.today().strftime('%d/%m/%Y')}")

c.drawString(50, 740, f"💰 Total de Vendas: R$ {total_vendas:,.2f}")
c.drawString(50, 720, f"🏆 Produto mais vendido: {produto_top}")

# Inserir gráfico no PDF
c.drawImage("outputs/vendas_por_mes.png", 50, 450, width=500, height=250)

c.save()
print("📄 Relatório PDF gerado em outputs/relatorio.pdf")