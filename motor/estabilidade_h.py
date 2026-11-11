"""Estabilidade da CTE-95 do cenário H em relação à semente do Monte Carlo (v13).
A cauda do cenário H é obtida por simulação (40 mil sorteios). Aqui a simulação é
repetida com dez sementes para medir o erro numérico e conferir se a fronteira muda."""
import csv, statistics as st
import cenario_h as ch
SEEDS = [20260911, 1, 2, 3, 5, 8, 13, 21, 34, 55]
CASOS = [("base", ("WL", 10), {}, {}), ("base", ("WL", 20), {}, {}), ("base", ("TP", 10), {}, {}),
         ("sem_parcelamento_sem_credito", ("TP", 10), {"parcelas": 1}, {"spread_ponte": float("inf"), "plusvalia": 0.50})]
linhas = []
for var, prod, skw, akw in CASOS:
    B, S, F = [], [], set()
    for sd in SEEDS:
        ch.SEMENTE = sd
        r = ch.avaliar_h(ch.SociedadeH(produto=prod, **skw), **akw)
        b, s = r["baseline_haveres"], r["seguro_buysell"]
        B.append(b["CTE95"]); S.append(s["CTE95"])
        F.add((int(not (s["E"] <= b["E"] and s["CTE95"] <= b["CTE95"])), int(not (b["E"] <= s["E"] and b["CTE95"] <= s["CTE95"]))))
    for nome, v in (("baseline_haveres", B), ("seguro_buysell", S)):
        linhas.append([var, f"{prod[0]}{prod[1]}", nome, round(st.mean(v), 2), round(min(v), 2), round(max(v), 2),
                       round(100 * (max(v) - min(v)) / st.mean(v), 3), len(F)])
with open("resultados/v13_estabilidade_h.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["variante", "produto", "estrategia", "cte95_media", "cte95_min", "cte95_max", "amplitude_pct", "configuracoes_de_fronteira"]); w.writerows(linhas)
for l in linhas: print(l)
