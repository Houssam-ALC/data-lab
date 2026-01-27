#!/usr/bin/env python3
"""
ETL Pipeline - Phase 3 : Insertion Postgres
"""

import csv
from pathlib import Path
from datetime import datetime
import psycopg2  # ✅ Driver PostgreSQL

def parse_row(row):
    """
    Parse une ligne CSV → types Python
    Retourne None si erreur
    """
    try:
        return {
            'event_time': datetime.strptime(row['event_time'], '%Y-%m-%d %H:%M:%S'),  # ✅ Sans .date()
            'source': row['source'],
            'value': float(row['value'])
        }
    except (ValueError, KeyError) as e:
        print(f"❌ Erreur parsing ligne {row}: {e}")
        return None

def main():
    # ========================================
    # 1. CONNEXION POSTGRES (AVANT tout)
    # ========================================
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="labdb",
        user="labuser",
        password="labpass"
    )
    cursor = conn.cursor()
    print("✅ Connecté à Postgres")
    
    # ========================================
    # 2. LECTURE + PARSING + INSERT
    # ========================================
    csv_path = Path("data/raw/events.csv")
    print(f"Lecture du fichier: {csv_path}")
    
    with csv_path.open() as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, 1):
            parsed = parse_row(row)
            if parsed:
                # INSERT ligne par ligne
                cursor.execute("""
                    INSERT INTO events (event_time, source, value) 
                    VALUES (%s, %s, %s)
                """, (parsed['event_time'], parsed['source'], parsed['value']))
                print(f"Ligne {i}: {parsed}")
    
    # ========================================
    # 3. COMMIT + FERMETURE
    # ========================================
    conn.commit()  # ✅ Sauvegarde TOUS les INSERT
    conn.close()
    print("✅ ETL terminé : données insérées en base !")

if __name__ == "__main__":
    main()
