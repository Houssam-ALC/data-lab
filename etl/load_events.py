#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ETL Pipeline : load_events.py
Charge les événements depuis CSV vers Postgres
"""

import csv
from pathlib import Path


def main():
    """Pipeline principal ETL."""
    # 1. Définir le chemin du fichier CSV
    csv_path = Path("data/raw/events.csv")
    
    print(f"Lecture du fichier: {csv_path}")
    
    # 2. Lire le CSV
    with csv_path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"Ligne: {row}")
    
    print("Lecture terminée.")


if __name__ == "__main__":
    main()
