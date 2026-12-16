#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Statický posudek dřevěných prvků zahradního domku 5x3 m v Pyšelích
Finální verze: 11 patek (3+3+3 pod domkem + 2 pod dřevníkem), terénní dřevník
Norma: ČSN EN 1995-1-1 (Eurokód 5), ČSN EN 1991 (Eurokód 1)
Materiál: Konstrukční řezivo KVH Nsi C24
"""

import io
import math
import sys
from dataclasses import dataclass
from typing import List, Tuple

# Zajištění UTF-8 výstupu na Windows
if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# ==============================================================================
# 1. NÁVRHOVÉ PARAMETRY A ZATÍŽENÍ (dle spec.md)
# ==============================================================================

LOKALITA = "Pyšely (okres Benešov, Středočeský kraj, 370 m n.m.)"

# Klimatická zatížení
SNIHOVA_OBLAST = 2
S_K = 1.00  # kN/m^2 (charakteristické zatížení sněhem na zemi)
MU_1 = 0.80  # tvarový součinitel pro pultovou střechu sklonu 7.6°
S_ROOF = MU_1 * S_K  # 0.80 kN/m^2 (na půdorysný průmět)

VETROVA_OBLAST = 2
V_B0 = 25.0  # m/s
Q_B = 0.39  # kN/m^2 (základní dyn. tlak)
Q_P = 0.60  # kN/m^2 (maximální dyn. tlak pro výšku 3 m, kat. terénu III)
C_PE_PRESS = 0.20  # součinitel tlaku větru na pultovou střechu (sklon < 10°)
W_PRESS = Q_P * C_PE_PRESS  # 0.12 kN/m^2

# Užitné zatížení podlahy domku
Q_K_FLOOR = 2.00  # kN/m^2 (rovnoměrné užitné zatížení)
Q_K_SCOOTER = 1.30  # kN (bodové břemeno: skútr 130 kg na jedno kolo)

# Stálé zatížení plášťů
G_K_ROOF = 0.20  # kN/m^2 (trapézový plech T18, latě, kontralatě, difuzní fólie)
G_K_FLOOR = 0.15  # kN/m^2 (OSB 3 tl. 22 mm)
RHO_WOOD = 4.20  # kN/m^3 (objemová tíha dřeva C24)

# Součinitele spolehlivosti zatížení (ČSN EN 1990)
GAMMA_G = 1.35  # stálé zatížení
GAMMA_Q = 1.50  # proměnné zatížení
PSI_0_WIND = 0.60  # součinitel kombinace pro vítr
PSI_2_SNOW = 0.00  # kvazistálá hodnota sněhu pro výšky < 1000 m

# ==============================================================================
# 2. MATERIÁLOVÉ CHARAKTERISTIKY DŘEVA (KVH C24)
# ==============================================================================

F_M_K = 24.0  # MPa (charakteristická pevnost v ohybu)
F_V_K = 4.0   # MPa (charakteristická pevnost ve smyku)
E_0_MEAN = 11000.0  # MPa (střední modul pružnosti)
E_0_05 = 7400.0     # MPa (5% kvantil modulu pružnosti)

GAMMA_M = 1.30  # dílčí součinitel materiálu pro masivní dřevo
K_MOD = 0.80   # třída provozu 2, krátkodobé/střednědobé zatížení (sníh/užitné)
K_DEF = 0.80   # součinitel dotvarování pro třídu provozu 2

# Návrhové pevnosti
F_M_D = K_MOD * (F_M_K / GAMMA_M)  # cca 14.77 MPa
F_V_D = K_MOD * (F_V_K / GAMMA_M)  # cca 2.46 MPa
K_CR = 0.67    # součinitel vlivu trhlin pro smyk dle EC5


@dataclass
class SectionResult:
    nazev: str
    b_mm: int
    h_mm: int
    L_m: float
    e_m: float
    M_Ed_kNm: float
    V_Ed_kN: float
    sigma_m_MPa: float
    tau_MPa: float
    w_inst_mm: float
    w_fin_mm: float
    w_inst_lim_mm: float
    w_fin_lim_mm: float
    vyuziti_ohyb_pct: float
    vyuziti_smyk_pct: float
    vyuziti_pruhyb_pct: float
    vyhovuje: bool
    poznámka: str


def posoudit_prvek(
    nazev: str,
    b_mm: int,
    h_mm: int,
    L_m: float,
    e_m: float,
    g_k_ploch: float,
    q_k_ploch: float,
    Q_k_bod: float = 0.0,
    sklon_deg: float = 0.0,
    w_inst_lim_ratio: float = 300.0,
    w_fin_lim_ratio: float = 250.0,
) -> SectionResult:
    """
    Provede posouzení prostého nosníku na ohyb, smyk a průhyb dle ČSN EN 1995-1-1.
    """
    b = b_mm / 1000.0  # m
    h = h_mm / 1000.0  # m
    A = b * h          # m^2
    W_y = (b * h**2) / 6.0  # m^3
    I_y = (b * h**3) / 12.0 # m^4

    # Vlastní tíha nosníku (kN/m)
    g_beam_k = A * RHO_WOOD

    # Spojité zatížení (kN/m)
    alpha_rad = math.radians(sklon_deg)
    cos_a = math.cos(alpha_rad)

    # Plošná zatížení přepočtená na linii nosníku
    g_lin_k = g_k_ploch * e_m + g_beam_k
    q_lin_k = q_k_ploch * e_m

    # Návrhové spojité zatížení pro MSÚ (kN/m)
    q_Ed_cont = (GAMMA_G * g_lin_k + GAMMA_Q * q_lin_k) * (cos_a if sklon_deg > 0 else 1.0)
    Q_Ed_point = GAMMA_Q * Q_k_bod

    # Vnitřní síly (prostý nosník)
    M_Ed = (q_Ed_cont * L_m**2) / 8.0 + (Q_Ed_point * L_m) / 4.0  # kNm
    V_Ed = (q_Ed_cont * L_m) / 2.0 + (Q_Ed_point / 2.0)           # kN

    # Napětí (MPa)
    sigma_m = (M_Ed / W_y) * 1e-3
    tau = (1.5 * V_Ed / (K_CR * A)) * 1e-3

    # Využití MSÚ
    eta_m = (sigma_m / F_M_D) * 100.0
    eta_v = (tau / F_V_D) * 100.0

    # Průhyby (MSP) - charakteristická kombinace
    E_kNm2 = E_0_MEAN * 1000.0

    w_inst_g = (5.0 * g_lin_k * L_m**4) / (384.0 * E_kNm2 * I_y)
    w_inst_q_cont = (5.0 * q_lin_k * L_m**4) / (384.0 * E_kNm2 * I_y)
    w_inst_q_point = (Q_k_bod * L_m**3) / (48.0 * E_kNm2 * I_y) if Q_k_bod > 0 else 0.0

    w_inst_q = w_inst_q_cont + w_inst_q_point
    w_inst = (w_inst_g + w_inst_q) * 1000.0  # mm

    # Konečný průhyb se zohledněním dotvarování
    w_fin = (w_inst_g * (1.0 + K_DEF) + w_inst_q * (1.0 + PSI_2_SNOW * K_DEF)) * 1000.0  # mm

    # Limity průhybu
    w_inst_lim = (L_m * 1000.0) / w_inst_lim_ratio
    w_fin_lim = (L_m * 1000.0) / w_fin_lim_ratio

    eta_w_inst = (w_inst / w_inst_lim) * 100.0
    eta_w_fin = (w_fin / w_fin_lim) * 100.0
    eta_pruhyb = max(eta_w_inst, eta_w_fin)

    vyhovuje = (eta_m <= 100.0) and (eta_v <= 100.0) and (eta_pruhyb <= 100.0)

    poznamka = "Vyhovuje s rezervou"
    if not vyhovuje:
        poznamka = "NEVYHOVUJE - nutno zvětšit průřez!"
    elif max(eta_m, eta_pruhyb) > 70.0:
        poznamka = "Vyhovuje (optimální ekonomický návrh)"

    return SectionResult(
        nazev=nazev,
        b_mm=b_mm,
        h_mm=h_mm,
        L_m=L_m,
        e_m=e_m,
        M_Ed_kNm=M_Ed,
        V_Ed_kN=V_Ed,
        sigma_m_MPa=sigma_m,
        tau_MPa=tau,
        w_inst_mm=w_inst,
        w_fin_mm=w_fin,
        w_inst_lim_mm=w_inst_lim,
        w_fin_lim_mm=w_fin_lim,
        vyuziti_ohyb_pct=eta_m,
        vyuziti_smyk_pct=eta_v,
        vyuziti_pruhyb_pct=eta_pruhyb,
        vyhovuje=vyhovuje,
        poznámka=poznamka,
    )


def main():
    print("=" * 80)
    print("STATICKÝ VÝPOČET - FINÁLNÍ NÁVRH (11 PATEK: 3+3+3 DOMEK + 2 DŘEVNÍK)")
    print(f"Lokalita: {LOKALITA}")
    print(f"Pevnostní třída dřeva: KVH C24 (f_m,d = {F_M_D:.2f} MPa)")
    print(f"Sníh: s = {S_ROOF} kN/m^2, Vítr: q_p = {Q_P} kN/m^2")
    print(f"Podlaha domku: q_k = {Q_K_FLOOR} kN/m^2, Skútr: Q_k = {Q_K_SCOOTER} kN")
    print("Dřevník: terénní dlažba na štěrku (žádné namáhání roštu)")
    print("=" * 80)

    vysledky: List[SectionResult] = []

    # --------------------------------------------------------------------------
    # 1. KROKEV PULTOVÉ STŘECHY (KVH 60x120 mm)
    # --------------------------------------------------------------------------
    # Rozpětí L = 3.0 m, osová rozteč e = 0.625 m, sklon = 7.6°
    q_roof_var = S_ROOF + PSI_0_WIND * W_PRESS  # 0.872 kN/m^2
    res_krokev = posoudit_prvek(
        nazev="Střešní krokev",
        b_mm=60,
        h_mm=120,
        L_m=3.00,
        e_m=0.625,
        g_k_ploch=G_K_ROOF,
        q_k_ploch=q_roof_var,
        sklon_deg=7.6,
    )
    vysledky.append(res_krokev)

    # --------------------------------------------------------------------------
    # 2. PODLAHOVÝ NOSNÍK (POLŠTÁŘ) - ROZPON 1.50 m (díky středové řadě patek)
    # --------------------------------------------------------------------------
    # Rozpětí L = 1.50 m, rozteč e = 0.50 m
    # Průřez KVH 60x120 mm
    res_podlaha_plosne = posoudit_prvek(
        nazev="Podlahový nosník (plošné q=2.0 kN/m2)",
        b_mm=60,
        h_mm=120,
        L_m=1.50,
        e_m=0.500,
        g_k_ploch=G_K_FLOOR,
        q_k_ploch=Q_K_FLOOR,
    )
    vysledky.append(res_podlaha_plosne)

    # --------------------------------------------------------------------------
    # 3. PODLAHOVÝ NOSNÍK - BODOVÉ ZATÍŽENÍ SKÚTREM (130 kg) NA ROZPONU 1.50 m
    # --------------------------------------------------------------------------
    res_podlaha_skutr = posoudit_prvek(
        nazev="Podlahový nosník (skútr Q=1.3 kN)",
        b_mm=60,
        h_mm=120,
        L_m=1.50,
        e_m=0.500,
        g_k_ploch=G_K_FLOOR,
        q_k_ploch=0.50,
        Q_k_bod=Q_K_SCOOTER,
    )
    vysledky.append(res_podlaha_skutr)

    # --------------------------------------------------------------------------
    # 4. HLAVNÍ PODÉLNÝ PRŮVLAK NA PATKÁCH (Rozpětí 2.0 m, 3 podélníky)
    # --------------------------------------------------------------------------
    # 3 podélné trámy na patkách (Y=0, Y=1.5m, Y=3.0m). Rozpětí L = 2.0 m.
    # Střední trám má největší zatěžovací šířku e = 1.50 m.
    # Profil: KVH 100x160 mm
    res_rost = posoudit_prvek(
        nazev="Podélný průvlak (patky L=2.0 m)",
        b_mm=100,
        h_mm=160,
        L_m=2.00,
        e_m=1.500,
        g_k_ploch=G_K_FLOOR + 0.12,
        q_k_ploch=Q_K_FLOOR,
    )
    vysledky.append(res_rost)

    # --------------------------------------------------------------------------
    # 5. POZEDNICE / VĚNEC NAD DŘEVNÍKEM (Rozpon 1.0 m, KVH 60x120 mm)
    # --------------------------------------------------------------------------
    res_pozednice = posoudit_prvek(
        nazev="Pozednice / věnec (rozpon L=1.0 m)",
        b_mm=60,
        h_mm=120,
        L_m=1.00,
        e_m=1.800,
        g_k_ploch=G_K_ROOF,
        q_k_ploch=q_roof_var,
    )
    vysledky.append(res_pozednice)

    # --------------------------------------------------------------------------
    # 6. PŘEKLAD OKNA V ČELNÍ STĚNĚ (L = 1.2 m, KVH 100x120 mm)
    # --------------------------------------------------------------------------
    res_preklad_okno = posoudit_prvek(
        nazev="Překlad okna (L=1.2 m)",
        b_mm=100,
        h_mm=120,
        L_m=1.20,
        e_m=1.800,
        g_k_ploch=G_K_ROOF,
        q_k_ploch=q_roof_var,
    )
    vysledky.append(res_preklad_okno)

    # --------------------------------------------------------------------------
    # 7. PŘEKLAD DVEŘÍ V BOČNÍ STĚNĚ (L = 1.1 m, KVH 60x120 mm)
    # --------------------------------------------------------------------------
    res_preklad_dvere = posoudit_prvek(
        nazev="Překlad dveří (L=1.1 m)",
        b_mm=60,
        h_mm=120,
        L_m=1.10,
        e_m=0.625,
        g_k_ploch=G_K_ROOF + 0.15,
        q_k_ploch=q_roof_var,
    )
    vysledky.append(res_preklad_dvere)

    # --------------------------------------------------------------------------
    # VÝPIS VÝSLEDKŮ
    # --------------------------------------------------------------------------
    print("\nSOUHRNNÁ TABULKA STATICKÉHO POSOUZENÍ (MSÚ a MSP):")
    print("-" * 96)
    header = (
        f"{'Konstrukční prvek':<32} | {'Profil':<8} | {'Rozpětí':<7} | "
        f"{'M_Ed':<8} | {'Ohyb':<7} | {'w_fin':<8} | {'Průhyb':<8} | {'Verdikt':<10}"
    )
    print(header)
    print("-" * 96)

    vse_ok = True
    for r in vysledky:
        profil = f"{r.b_mm}x{r.h_mm}"
        rozpeti = f"{r.L_m:.2f} m"
        verdikt = "VYHOVUJE" if r.vyhovuje else "NEVYHOVUJE"
        if not r.vyhovuje:
            vse_ok = False
        row = (
            f"{r.nazev:<32} | {profil:<8} | {rozpeti:<7} | "
            f"{r.M_Ed_kNm:>5.2f} kNm | {r.vyuziti_ohyb_pct:>5.1f} % | "
            f"{r.w_fin_mm:>4.1f} mm | {r.vyuziti_pruhyb_pct:>6.1f} % | {verdikt:<10}"
        )
        print(row)

    print("-" * 96)

    print("\nPODROBNÝ ROZBOR A ZHODNOCENÍ (11 PATEK):")
    for r in vysledky:
        print(f"\n* [{r.nazev}] (KVH {r.b_mm}x{r.h_mm} mm, L = {r.L_m:.2f} m, osová rozteč = {r.e_m:.3f} m):")
        print(f"  - Ohybové napětí sigma_m,d = {r.sigma_m_MPa:.2f} MPa / {F_M_D:.2f} MPa -> využití: {r.vyuziti_ohyb_pct:.1f} %")
        print(f"  - Smykové napětí tau_d     = {r.tau_MPa:.2f} MPa / {F_V_D:.2f} MPa -> využití: {r.vyuziti_smyk_pct:.1f} %")
        print(f"  - Okamžitý průhyb w_inst   = {r.w_inst_mm:.2f} mm (limit L/300 = {r.w_inst_lim_mm:.2f} mm)")
        print(f"  - Konečný průhyb w_fin     = {r.w_fin_mm:.2f} mm (limit L/250 = {r.w_fin_lim_mm:.2f} mm) -> využití: {r.vyuziti_pruhyb_pct:.1f} %")
        print(f"  - Výsledek: {r.poznámka}")

    print("\n" + "=" * 80)
    if vse_ok:
        print("CELKOVÝ STATICKÝ ZÁVĚR: VŠECHNY PRŮŘEZY BEZPEČNĚ VYHOVUJÍ!")
        print("Podlahové nosníky na rozponu 1,5 m mají minimální průhyb (kolem 1 mm).")
        print("Podlaha domku bude maximálně tuhá a stabilní i pro pojezd skútru.")
    else:
        print("POZOR: Některé průřezy překračují normové limity, je nutné provést úpravu dimenzí.")
    print("=" * 80)

    return vysledky


if __name__ == "__main__":
    main()
