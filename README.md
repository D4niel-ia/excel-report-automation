# 📊 Automação de Relatórios Excel/CSV

Projeto em Python para automatizar relatórios de vendas, com geração de planilha organizada, gráficos e relatório em PDF.

## 🚀 Tecnologias
- Python 3.x
- Pandas
- Matplotlib
- ReportLab

## 📂 Estrutura
- `data/vendas.xlsx` → dados de entrada
- `outputs/resumo.xlsx` → planilha organizada
- `outputs/vendas_por_mes.png` → gráfico gerado
- `outputs/relatorio.pdf` → relatório final

## ▶️ Como executar
```bash
git clone https://github.com/SEU_USUARIO/excel-report-automation.git
cd excel-report-automation
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
python main.py

📌 Exemplo de Relatório

Total de vendas
Produto mais vendido
Gráfico de vendas por mês
