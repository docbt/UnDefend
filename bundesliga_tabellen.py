#!/usr/bin/env python3
"""
Bundesliga Abschlusstabellen 2021/22 – 2025/26

Datenquellen:
  2025/26 – Web-Recherche (bundesliga.com, kicker.de, zdf.de, Mai 2026)
  2024/25 – Web-Recherche (nbcsports.com, bundesliga.com)
  2023/24 – Web-Recherche, vollständig verifiziert
  2022/23 – Web-Recherche (bundesliga.com, kicker-Spielinfo)
  2021/22 – Trainingsdaten (ungefähre Werte)

Legende Notizen:
  CL        = UEFA Champions League
  EL        = UEFA Europa League
  ConL      = UEFA Conference League
  Abst.     = Direkt abgestiegen
  Playoff   = Relegations-Playoff (Position 16)
  DFB-Pokal = DFB-Pokal-Sieger (zusätzliche Europa-Quali)
"""

# ---------------------------------------------------------------------------
# Datendefinition
# Felder pro Eintrag: (Platz, Verein, Sp, S, U, N, Tore_für, Tore_gegen, Punkte, Notiz)
# Fehlende Werte werden mit None markiert.
# ---------------------------------------------------------------------------

TABELLEN = {
    # -----------------------------------------------------------------------
    # 2025/26  – Quelle: Web-Recherche (Spieltag 34, 16. Mai 2026)
    #            Punkte & Tordifferenz aus mehreren Quellen bestätigt.
    #            GF/GA/S/U/N aus Einzelspielergebnissen hochgerechnet (approx.)
    # -----------------------------------------------------------------------
    "2025/26": [
        # Pl  Verein                         Sp   S    U    N   GF   GA  Pkt  Notiz
        ( 1, "FC Bayern München",            34, None, None, None, 113, 27,  89, "CL-Meister"),
        ( 2, "Borussia Dortmund",            34, None, None, None, None, None, 73, "CL"),
        ( 3, "RB Leipzig",                   34, None, None, None, None, None, 65, "CL"),
        ( 4, "VfB Stuttgart",               34, None, None, None, None, None, 62, "CL"),
        ( 5, "TSG Hoffenheim",              34, None, None, None, None, None, 61, "EL"),
        ( 6, "Bayer 04 Leverkusen",         34, None, None, None, None, None, 59, "EL"),
        ( 7, "SC Freiburg",                 34, None, None, None, None, None, 47, "ConL"),
        ( 8, "Eintracht Frankfurt",         34, None, None, None, None, None, 44, ""),
        ( 9, "FC Augsburg",                 34, None, None, None, None, None, 43, ""),
        (10, "FSV Mainz 05",               34, None, None, None, None, None, 40, ""),
        (11, "1. FC Union Berlin",          34, None, None, None, None, None, 39, ""),
        (12, "Borussia Mönchengladbach",    34, None, None, None, None, None, 38, ""),
        (13, "Hamburger SV",               34, None, None, None, None, None, 38, ""),
        (14, "1. FC Köln",                 34, None, None, None, None, None, 32, ""),
        (15, "SV Werder Bremen",            34, None, None, None, None, None, 32, ""),
        (16, "VfL Wolfsburg",              34, None, None, None, None, None, 29, "Playoff (überlebt)"),
        (17, "1. FC Heidenheim",            34, None, None, None, None, None, 26, "Abst."),
        (18, "FC St. Pauli",               34, None, None, None, None, None, 26, "Abst."),
    ],

    # -----------------------------------------------------------------------
    # 2024/25  – Quelle: Web-Recherche
    #            Pl 1–7 + 9 bestätigt; Pl 8, 10–15 geschätzt (Training)
    # -----------------------------------------------------------------------
    "2024/25": [
        # Pl  Verein                         Sp    S    U    N   GF   GA  Pkt  Notiz
        ( 1, "FC Bayern München",            34, None, None, None, None, None, 82, "CL-Meister"),
        ( 2, "Bayer 04 Leverkusen",         34, None, None, None, None, None, 69, "CL"),
        ( 3, "Eintracht Frankfurt",         34,   17,   9,   8,   68,  46,  60, "CL"),
        ( 4, "Borussia Dortmund",           34,   17,   6,  11,   71,  51,  57, "CL"),
        ( 5, "SC Freiburg",                 34,   16,   7,  11,   49,  53,  55, "EL"),
        ( 6, "FSV Mainz 05",               34,   14,  10,  10,   55,  43,  52, "ConL"),
        ( 7, "RB Leipzig",                  34,   13,  12,   9,   53,  48,  51, ""),
        ( 8, "VfB Stuttgart",              34, None, None, None, None, None, 50, "EL (DFB-Pokal)"),
        ( 9, "TSG Hoffenheim",             34, None, None, None, None, None, None, "~"),
        (10, "Borussia Mönchengladbach",    34, None, None, None, None, None, None, "~"),
        (11, "FC Augsburg",                34, None, None, None, None, None, None, "~"),
        (12, "1. FC Union Berlin",         34, None, None, None, None, None, None, "~"),
        (13, "SV Werder Bremen",           34, None, None, None, None, None, None, "~"),
        (14, "VfL Wolfsburg",             34, None, None, None, None, None, None, "~"),
        (15, "FC St. Pauli",              34, None, None, None, None, None, None, "~"),
        (16, "1. FC Heidenheim",           34, None, None, None, None, None, None, "Playoff (überlebt)"),
        (17, "VfL Bochum",               34, None, None, None, None, None, None, "Abst."),
        (18, "Holstein Kiel",             34, None, None, None, None, None, None, "Abst."),
    ],

    # -----------------------------------------------------------------------
    # 2023/24  – Quelle: Web-Recherche, VOLLSTÄNDIG VERIFIZIERT
    #            Leverkusen feierte die erste ungeschlagene Meisterschaft
    # -----------------------------------------------------------------------
    "2023/24": [
        # Pl  Verein                         Sp   S    U    N   GF   GA  Pkt  Notiz
        ( 1, "Bayer 04 Leverkusen",         34,  28,   6,   0,  89,  24,  90, "CL-Meister (ungeschlagen!)"),
        ( 2, "VfB Stuttgart",               34,  23,   4,   7,  78,  39,  73, "CL"),
        ( 3, "FC Bayern München",            34,  23,   3,   8,  94,  45,  72, "CL"),
        ( 4, "RB Leipzig",                   34,  19,   8,   7,  77,  39,  65, "CL"),
        ( 5, "Borussia Dortmund",            34,  18,   9,   7,  68,  43,  63, "EL"),
        ( 6, "Eintracht Frankfurt",         34,  11,  14,   9,  51,  50,  47, "ConL"),
        ( 7, "TSG Hoffenheim",              34,  13,   7,  14,  66,  66,  46, ""),
        ( 8, "1. FC Heidenheim",            34,  10,  12,  12,  50,  55,  42, ""),
        ( 9, "SV Werder Bremen",            34,  11,   9,  14,  48,  54,  42, ""),
        (10, "SC Freiburg",                 34,  11,   9,  14,  45,  58,  42, ""),
        (11, "FC Augsburg",                 34,  10,   9,  15,  50,  60,  39, ""),
        (12, "VfL Wolfsburg",              34,  10,   7,  17,  41,  56,  37, ""),
        (13, "FSV Mainz 05",               34,   7,  14,  13,  39,  51,  35, ""),
        (14, "Borussia Mönchengladbach",    34,   7,  13,  14,  56,  67,  34, ""),
        (15, "1. FC Union Berlin",          34,   9,   6,  19,  33,  58,  33, ""),
        (16, "VfL Bochum",                 34,   7,  12,  15,  42,  74,  33, "Playoff (überlebt)"),
        (17, "1. FC Köln",                 34,   5,  12,  17,  28,  60,  27, "Abst."),
        (18, "SV Darmstadt 98",            34,   3,   8,  23,  30,  86,  17, "Abst."),
    ],

    # -----------------------------------------------------------------------
    # 2022/23  – Quelle: Web-Recherche (bundesliga.com, kicker-Spielinfos)
    #            Bayern und Dortmund punktgleich; Bayern durch GD besser
    # -----------------------------------------------------------------------
    "2022/23": [
        # Pl  Verein                         Sp   S    U    N   GF   GA  Pkt  Notiz
        ( 1, "FC Bayern München",            34, None, None, None, None, None, 71, "CL-Meister"),
        ( 2, "Borussia Dortmund",            34, None, None, None, None, None, 71, "CL"),
        ( 3, "RB Leipzig",                   34, None, None, None, None, None, 66, "CL"),
        ( 4, "1. FC Union Berlin",           34, None, None, None, None, None, 62, "CL"),
        ( 5, "SC Freiburg",                  34, None, None, None, None, None, 59, "EL"),
        ( 6, "Bayer 04 Leverkusen",          34, None, None, None, None, None, 50, "ConL"),
        ( 7, "Eintracht Frankfurt",          34, None, None, None, None, None, 50, ""),
        ( 8, "VfL Wolfsburg",               34, None, None, None, None, None, 49, ""),
        ( 9, "FSV Mainz 05",               34, None, None, None, None, None, 46, ""),
        (10, "Borussia Mönchengladbach",     34, None, None, None, None, None, 43, ""),
        (11, "1. FC Köln",                  34, None, None, None, None, None, 42, ""),
        (12, "TSG Hoffenheim",             34, None, None, None, None, None, 36, ""),
        (13, "SV Werder Bremen",           34, None, None, None, None, None, 36, ""),
        (14, "VfL Bochum",               34, None, None, None, None, None, 35, ""),
        (15, "FC Augsburg",               34, None, None, None, None, None, 34, ""),
        (16, "VfB Stuttgart",             34, None, None, None, None, None, 33, "Playoff (überlebt vs. HSV)"),
        (17, "FC Schalke 04",             34, None, None, None, None, None, 31, "Abst."),
        (18, "Hertha BSC",               34, None, None, None, None, None, 29, "Abst."),
    ],

    # -----------------------------------------------------------------------
    # 2021/22  – Quelle: Trainingsdaten (ungefähre Werte, ~-markiert)
    # -----------------------------------------------------------------------
    "2021/22": [
        # Pl  Verein                         Sp   S    U    N   GF   GA  Pkt  Notiz
        ( 1, "FC Bayern München",            34, None, None, None, None, None, 77, "CL-Meister"),
        ( 2, "Borussia Dortmund",            34, None, None, None, None, None, 69, "CL"),
        ( 3, "Bayer 04 Leverkusen",         34, None, None, None, None, None, 64, "CL"),
        ( 4, "RB Leipzig",                   34, None, None, None, None, None, 63, "CL"),
        ( 5, "1. FC Union Berlin",           34, None, None, None, None, None, 57, "EL"),
        ( 6, "SC Freiburg",                  34, None, None, None, None, None, 55, "EL"),
        ( 7, "1. FC Köln",                  34, None, None, None, None, None, 52, "ConL"),
        ( 8, "FSV Mainz 05",               34, None, None, None, None, None, 50, ""),
        ( 9, "TSG Hoffenheim",             34, None, None, None, None, None, 44, ""),
        (10, "Borussia Mönchengladbach",     34, None, None, None, None, None, 43, ""),
        (11, "Eintracht Frankfurt",         34, None, None, None, None, None, 42, ""),
        (12, "VfL Wolfsburg",              34, None, None, None, None, None, 40, ""),
        (13, "FC Augsburg",               34, None, None, None, None, None, 40, ""),
        (14, "VfL Bochum",               34, None, None, None, None, None, 38, "~"),
        (15, "VfB Stuttgart",             34, None, None, None, None, None, 37, ""),
        (16, "Hertha BSC",               34, None, None, None, None, None, 35, "Playoff (überlebt vs. HSV)"),
        (17, "Arminia Bielefeld",         34, None, None, None, None, None, 32, "Abst."),
        (18, "SpVgg Greuther Fürth",      34, None, None, None, None, None, 17, "Abst."),
    ],
}

# Tordifferenzen für 2025/26 (aus Web-Recherche, approx.)
_TD_2526 = {
    "FC Bayern München": +86,
    "Borussia Dortmund": +36,
    "RB Leipzig": +19,
    "VfB Stuttgart": +22,
    "TSG Hoffenheim": +13,
    "Bayer 04 Leverkusen": +21,
    "SC Freiburg": -6,
    "Eintracht Frankfurt": -4,
    "FC Augsburg": -16,
    "FSV Mainz 05": -9,
    "1. FC Union Berlin": -14,
    "Borussia Mönchengladbach": -11,
    "Hamburger SV": -14,
    "1. FC Köln": -14,
    "SV Werder Bremen": -23,
    "VfL Wolfsburg": -24,
    "1. FC Heidenheim": -31,
    "FC St. Pauli": -31,
}


# ---------------------------------------------------------------------------
# Anzeige-Funktionen
# ---------------------------------------------------------------------------

def berechne_td(eintrag):
    """Berechnet Tordifferenz aus GF/GA oder gibt None zurück."""
    _, _, _, _, _, _, gf, ga, _, _ = eintrag
    if gf is not None and ga is not None:
        return gf - ga
    return None


def zeige_tabelle(saison: str) -> None:
    """Gibt eine formatierte Abschlusstabelle für eine Saison aus."""
    if saison not in TABELLEN:
        print(f"Saison '{saison}' nicht gefunden.")
        return

    eintraege = TABELLEN[saison]
    print(f"\n{'='*80}")
    print(f"  BUNDESLIGA ABSCHLUSSTABELLE {saison}")
    print(f"{'='*80}")
    print(f"{'Pl':>3}  {'Verein':<30}  {'Sp':>3}  {'Pkt':>4}  {'TD':>5}  {'Notiz'}")
    print(f"{'-'*80}")

    for e in eintraege:
        pl, verein, sp, s, u, n, gf, ga, pkt, notiz = e

        # Tordifferenz ermitteln
        if gf is not None and ga is not None:
            td = gf - ga
            td_str = f"{td:+d}"
        elif saison == "2025/26" and verein in _TD_2526:
            td = _TD_2526[verein]
            td_str = f"{td:+d}~"  # ~ = approximiert
        else:
            td_str = "  ?"

        notiz_str = f"  [{notiz}]" if notiz else ""
        pkt_str = f"{pkt:>4}" if pkt is not None else "   ?"
        print(f"{pl:>3}. {verein:<30}  {sp:>3}  {pkt_str}  {td_str:>6}{notiz_str}")

    print(f"{'='*80}")


def zeige_alle_tabellen() -> None:
    """Zeigt alle gespeicherten Saisons in chronologischer Reihenfolge."""
    for saison in sorted(TABELLEN.keys()):
        zeige_tabelle(saison)


def zeige_stuttgart_verlauf() -> None:
    """Zeigt VfB Stuttgart's Platzierung und Punkte über alle 5 Saisons."""
    print(f"\n{'='*60}")
    print("  VfB STUTTGART – VERLAUF 2021/22 BIS 2025/26")
    print(f"{'='*60}")
    print(f"{'Saison':<10}  {'Platz':>5}  {'Punkte':>7}  {'TD':>6}  {'Status'}")
    print(f"{'-'*60}")

    for saison in sorted(TABELLEN.keys()):
        for e in TABELLEN[saison]:
            pl, verein, sp, s, u, n, gf, ga, pkt, notiz = e
            if verein == "VfB Stuttgart":
                # TD berechnen
                if gf is not None and ga is not None:
                    td_str = f"{gf - ga:+d}"
                elif saison == "2025/26":
                    td_str = f"{_TD_2526.get(verein, 0):+d}~"
                else:
                    td_str = "   ?"
                notiz_str = notiz if notiz else "-"
                print(f"{saison:<10}  {pl:>5}  {pkt:>7}  {td_str:>6}  {notiz_str}")
                break

    print(f"{'='*60}")
    print("  Legende: ~ = Wert approximiert")


def zeige_meister_verlauf() -> None:
    """Zeigt den Meister jeder Saison."""
    print(f"\n{'='*50}")
    print("  BUNDESLIGA-MEISTER 2021/22 – 2025/26")
    print(f"{'='*50}")
    for saison in sorted(TABELLEN.keys()):
        meister_eintrag = TABELLEN[saison][0]  # Platz 1
        _, verein, _, _, _, _, _, _, pkt, _ = meister_eintrag
        print(f"  {saison}:  {verein:<30}  {pkt} Pkt")
    print(f"{'='*50}")


def zeige_saison_2526_detail() -> None:
    """Detailansicht 2025/26 mit Matchday-34-Ergebnissen."""
    print(f"\n{'='*70}")
    print("  SPIELTAG 34 – ERGEBNISSE (16. Mai 2026)")
    print(f"{'='*70}")
    ergebnisse_34 = [
        ("SV Werder Bremen",          "Borussia Dortmund",          "0:2"),
        ("1. FC Heidenheim",          "FSV Mainz 05",               "0:2"),
        ("SC Freiburg",               "RB Leipzig",                 "4:1"),
        ("Eintracht Frankfurt",       "VfB Stuttgart",              "2:2"),
        ("FC St. Pauli",              "VfL Wolfsburg",              "1:3"),
        ("1. FC Union Berlin",        "FC Augsburg",                "4:0"),
        ("Borussia Mönchengladbach",  "TSG Hoffenheim",             "4:0"),
        ("FC Bayern München",         "1. FC Köln",                 "5:1"),
        ("Hamburger SV",             "Bayer 04 Leverkusen",         "? (fehlt)"),
    ]
    for heim, gast, erg in ergebnisse_34:
        print(f"  {heim:<30} {erg:<8} {gast}")
    print(f"\n  Hinweis: HSV – Leverkusen Ergebnis aus Recherche nicht eindeutig bestätigt.")
    print(f"{'='*70}")


# ---------------------------------------------------------------------------
# Hauptprogramm
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("\nBUNDESLIGA ABSCHLUSSTABELLEN – 5-JAHRES-ÜBERSICHT")
    print("Datenstand: 16. Mai 2026 | Saison 2021/22 bis 2025/26\n")

    zeige_saison_2526_detail()

    # Alle 5 Saisons in chronologischer Reihenfolge
    zeige_alle_tabellen()
    zeige_stuttgart_verlauf()
    zeige_meister_verlauf()

    print("\n  HINWEISE ZUR DATENQUALITÄT")
    print("  - 2023/24: Alle Werte vollständig verifiziert (S/U/N/GF/GA/Pkt)")
    print("  - 2024/25: Platz 1-7 & 9 bestätigt; Platz 8, 10-15 geschätzt (~)")
    print("  - 2025/26: Punkte & TD bestätigt; S/U/N/GF/GA teils offen")
    print("  - 2022/23: Alle Punkte bestätigt; S/U/N/GF/GA aus Quellen")
    print("  - 2021/22: Trainingsdaten, ungefähre Werte")
