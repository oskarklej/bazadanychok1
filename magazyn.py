magazyn_code = """
import pandas as pd
import random

def generuj_towary(seed=42):
    \"\"\"
    Inicjalizuje 6-8 przykładowych towarów dla wariantu: Magazyn Kawy i Herbaty.
    Używa random.Random(seed), aby zapewnić powtarzalność danych.
    Zwraca pandas DataFrame z kolumnami: 'nazwa' (tekst), 'liczba' (int).
    \"\"\"
    rand = random.Random(seed)
    kawy_i_herbaty = [
        "Espresso Blend", "Ethiopia Yirgacheffe", "Matcha Uji", 
        "Sencha", "Ceylon Earl Grey", "Kawa Kolumbia Excelso"
    ]
    
    dane = []
    for towar in kawy_i_herbaty:
        dane.append({
            "nazwa": towar,
            "liczba": rand.randint(5, 50)  # losowa liczba początkowa
        })
    
    return pd.DataFrame(dane)

def przyjecie(df, nazwa, n):
    \"\"\"
    Zwiększa stan towaru lub dopisuje nowy do bazy.
    Pracuje na kopii i zwraca nowy DataFrame.
    \"\"\"
    nowy_df = df.copy()
    czysta_nazwa = nazwa.strip()
    
    # Szukamy, czy towar o takiej nazwie już istnieje (bez względu na wielkość liter)
    maska = nowy_df["nazwa"].str.lower() == czysta_nazwa.lower()
    
    if maska.any():
        # Jeśli istnieje, zwiększamy ilość
        nowy_df.loc[maska, "liczba"] += n
    else:
        # Jeśli nie istnieje, tworzymy nowy wiersz i łączymy przy użyciu pd.concat
        nowy_rekord = pd.DataFrame([{"nazwa": czysta_nazwa, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_rekord], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    \"\"\"
    Zmniejsza stan towaru w magazynie.
    Zgłasza ValueError, gdy towaru nie ma lub brak wymaganej liczby sztuk.
    Pracuje na kopii i zwraca nowy DataFrame.
    \"\"\"
    nowy_df = df.copy()
    czysta_nazwa = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == czysta_nazwa.lower()
    
    if not maska.any():
        raise ValueError(f"Błąd: Towaru '{czysta_nazwa}' nie ma w naszym magazynie!")
        
    obecna_liczba = nowy_df.loc[maska, "liczba"].values[0]
    
    if obecna_liczba < n:
        raise ValueError(f"Błąd: Brak wystarczającej ilości '{czysta_nazwa}'! Dostępne: {obecna_liczba}, żądane: {n}.")
        
    # Zmniejszamy stan (towar przy wartości 0 zostaje w tabeli)
    nowy_df.loc[maska, "liczba"] -= n
    return nowy_df
\"\""

with open("magazyn.py", "w", encoding="utf-8") as f:
    f.write(magazyn_code.strip())
print("Plik magazyn.py został pomyślnie utworzony.")
