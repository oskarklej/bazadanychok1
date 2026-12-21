magazyn_czysty_kod = r"""
import pandas as pd
import random

def generuj_towary(seed=42):
    rand = random.Random(seed)
    kawy_i_herbaty = [
        "Espresso Blend", "Ethiopia Yirgacheffe", "Matcha Uji",
        "Sencha", "Ceylon Earl Grey", "Kawa Kolumbia Excelso"
    ]
    
    dane = []
    for towar in kawy_i_herbaty:
        dane.append({
            "nazwa": towar,
            "liczba": rand.randint(5, 50)
        })
    
    return pd.DataFrame(dane)

def przyjecie(df, nazwa, n):
    nowy_df = df.copy()
    czysta_nazwa = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == czysta_nazwa.lower()
    
    if maska.any():
        nowy_df.loc[maska, "liczba"] += n
    else:
        nowy_rekord = pd.DataFrame([{"nazwa": czysta_nazwa, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_rekord], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    nowy_df = df.copy()
    czysta_nazwa = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == czysta_nazwa.lower()
    
    if not maska.any():
        raise ValueError(f"Błąd: Towaru '{czysta_nazwa}' nie ma w naszym magazynie!")
        
    obecna_liczba = nowy_df.loc[maska, "liczba"].values[0]
    
    if obecna_liczba < n:
        raise ValueError(f"Błąd: Brak wystarczającej ilości '{czysta_nazwa}'! Dostępne: {obecna_liczba}, żądane: {n}.")
        
    nowy_df.loc[maska, "liczba"] -= n
    return nowy_df
"""

with open("magazyn.py", "w", encoding="utf-8") as f:
    f.write(magazyn_czysty_kod.strip())
print("Plik magazyn.py został poprawnie nadpisany.")
