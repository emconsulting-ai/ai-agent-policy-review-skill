#!/usr/bin/env python3
"""Gera a matriz de lacunas (.xlsx ou .csv) de uma auditoria de norma de IA.

Uso:
    python scripts/gap_matrix.py examples/achados_exemplo.json --out output/matriz_lacunas.xlsx

Formato do JSON:
{
  "organizacao": "Organização Exemplo",
  "documento": "Minuta da Norma de Agentes de IA v0.3",
  "achados": [
    {"id": "A2", "tema": "Liderança", "status": "Parcial", "clausula": "3.1",
     "recomendacao": "...", "prioridade": "Alta"}
  ]
}
"""
import argparse
import csv
import json
import os
import sys
from collections import Counter

STATUS_VALIDOS = ["Atende", "Parcial", "Não atende", "N/A"]
PRIORIDADES = ["Alta", "Média", "Baixa", ""]
CORES = {"Atende": "C6EFCE", "Parcial": "FFEB9C", "Não atende": "FFC7CE", "N/A": "EDEDED"}
COLUNAS = ["id", "tema", "status", "clausula", "recomendacao", "prioridade"]
TITULOS = ["Id", "Tema", "Status", "Cláusula da minuta", "Recomendação", "Prioridade"]


def validar(achados):
    erros = []
    for i, a in enumerate(achados, 1):
        if a.get("status") not in STATUS_VALIDOS:
            erros.append(f"achado {i} ({a.get('id')}): status inválido '{a.get('status')}'")
        if a.get("prioridade", "") not in PRIORIDADES:
            erros.append(f"achado {i} ({a.get('id')}): prioridade inválida '{a.get('prioridade')}'")
        if a.get("status") in ("Parcial", "Não atende") and not a.get("recomendacao"):
            erros.append(f"achado {i} ({a.get('id')}): falta recomendação")
    return erros


def ordenar(achados):
    peso = {"Alta": 0, "Média": 1, "Baixa": 2, "": 3}
    return sorted(achados, key=lambda a: (peso.get(a.get("prioridade", ""), 3), a.get("id", "")))


def salvar_csv(dados, achados, caminho):
    with open(caminho, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(TITULOS)
        for a in achados:
            w.writerow([a.get(c, "") for c in COLUNAS])


def salvar_xlsx(dados, achados, caminho):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill

    wb = Workbook()
    ws = wb.active
    ws.title = "Matriz de lacunas"
    ws.append([f"{dados.get('organizacao', '')} — {dados.get('documento', '')}"])
    ws["A1"].font = Font(bold=True, size=12)
    ws.append([])
    ws.append(TITULOS)
    for cell in ws[3]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="111111")
    for a in achados:
        ws.append([a.get(c, "") for c in COLUNAS])
        st = ws.cell(row=ws.max_row, column=3)
        st.fill = PatternFill("solid", fgColor=CORES.get(a.get("status"), "FFFFFF"))
    for col, largura in zip("ABCDEF", [7, 26, 13, 18, 70, 11]):
        ws.column_dimensions[col].width = largura
    for row in ws.iter_rows(min_row=4):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A4"

    resumo = wb.create_sheet("Resumo")
    resumo.append(["Status", "Quantidade"])
    cont = Counter(a.get("status") for a in achados)
    for s in STATUS_VALIDOS:
        resumo.append([s, cont.get(s, 0)])
    resumo.append(["Total", len(achados)])
    wb.save(caminho)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("json")
    p.add_argument("--out", default="output/matriz_lacunas.xlsx")
    args = p.parse_args()

    with open(args.json, encoding="utf-8") as f:
        dados = json.load(f)
    achados = dados.get("achados", [])
    erros = validar(achados)
    if erros:
        print("Erros no JSON:\n- " + "\n- ".join(erros), file=sys.stderr)
        sys.exit(1)
    achados = ordenar(achados)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    if args.out.lower().endswith(".csv"):
        salvar_csv(dados, achados, args.out)
    else:
        salvar_xlsx(dados, achados, args.out)
    cont = Counter(a["status"] for a in achados)
    print(f"Matriz salva em {args.out} — " + ", ".join(f"{s}: {cont.get(s, 0)}" for s in STATUS_VALIDOS))


if __name__ == "__main__":
    main()
