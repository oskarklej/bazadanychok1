import os

# 1. Nadpisujemy magazyn.py z obsługa cen towarow
magazyn_z_cenami = """import pandas as pd
import random

def generuj_towary(seed=42):
    \"\"\"
    Inicjalizuje przykladowe towary z kolumnami 'nazwa', 'liczba' oraz dodatkowo 'cena'.
    Uzywa random.Random(seed), aby dane byly powtarzalne.
    \"\"\"
    rand = random.Random(seed)
    kawy_i_herbaty = [
        "Espresso Blend", "Ethiopia Yirgacheffe", "Matcha Uji",
        "Sencha", "Ceylon Earl Grey", "Kawa Kolumbia Excelso"
    ]
    
    dane = []
    for towar in kawy_i_herbaty:
        # Generujemy cene z przedzialu 12.00 - 149.00 PLN
        cena = round(rand.uniform(12.0, 149.0), 2)
        dane.append({
            "nazwa": towar,
            "liczba": rand.randint(5, 50),
            "cena": cena
        })
    
    return pd.DataFrame(dane)

def przyjecie(df, nazwa, n, cena=0.0):
    \"\"\"
    Przyjmuje towar do magazynu. Jesli towar juz istnieje, zachowuje dotychczasowa cene.
    Jesli jest nowy, ustala podana cene.
    \"\"\"
    nowy_df = df.copy()
    czysta_nazwa = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == czysta_nazwa.lower()
    
    if maska.any():
        nowy_df.loc[maska, "liczba"] += n
    else:
        # Dopisujemy nowy rekord wraz z podana cena
        nowy_rekord = pd.DataFrame([{"nazwa": czysta_nazwa, "liczba": n, "cena": round(cena, 2)}])
        nowy_df = pd.concat([nowy_df, nowy_rekord], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    \"\"\"
    Zmniejsza stan magazynowy o podana ilosc.
    \"\"\"
    nowy_df = df.copy()
    czysta_nazwa = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == czysta_nazwa.lower()
    
    if not maska.any():
        raise ValueError(f"Blad: Towaru '{czysta_nazwa}' nie ma w naszym magazynie!")
        
    obecna_liczba = nowy_df.loc[maska, "liczba"].values[0]
    
    if obecna_liczba < n:
        raise ValueError(f"Blad: Brak wystarczajacej ilosci '{czysta_nazwa}'! Dostepne: {obecna_liczba}, zadane: {n}.")
        
    nowy_df.loc[maska, "liczba"] -= n
    return nowy_df
"""

with open("magazyn.py", "w", encoding="utf-8") as f:
    f.write(magazyn_z_cenami.strip())
    f.flush()
    os.fsync(f.fileno())

# 2. Nadpisujemy app.py z interfejsem obslugujacym wprowadzanie i wyswietlanie cen
app_z_cenami = """import streamlit as st
import pandas as pd
import magazyn

st.set_page_config(page_title="System Magazynowy z Cenami", layout="centered")
st.title("☕ System Magazynu Kawy i Herbaty z Cenami")

if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

st.subheader("🔄 Rejestracja Operacji Magazynowej")

with st.form(key="formularz_magazynu", clear_on_submit=False):
    lista_aktualnych = st.session_state["towary"]["nazwa"].tolist()
    wybor_towaru = st.selectbox("Wybierz istniejacy towar:", ["-- Nowy towar --"] + lista_aktualnych)
    
    wpisany_nowy_towar = st.text_input("Lub wpisz nazwe nowego towaru (tylko do przyjec):", "")
    
    # Dodatkowe pole na wpisanie ceny przy zakladaniu nowego towaru
    cena_nowego = st.number_input("Cena jednostkowa (tylko dla nowego towaru, w PLN):", min_value=0.0, step=0.5, value=15.0)
    
    ostateczna_nazwa = wpisany_nowy_towar.strip() if wybor_towaru == "-- Nowy towar --" else wybor_towaru
    ilosc = st.number_input("Okresl ilosc (min. 1):", min_value=1, step=1, value=1)
    rodzaj_operacji = st.radio("Typ operacji:", ["Przyjecie", "Wydanie"])
    
    przycisk_zatwierdz = st.form_submit_button("Zatwierdz")

if przycisk_zatwierdz:
    if not ostateczna_nazwa or ostateczna_nazwa == "-- Nowy towar --":
        st.error("Blad: Nie wskazano ani nie wpisano zadnego towaru!")
    else:
        try:
            if rodzaj_operacji == "Przyjecie":
                # Przekazujemy rowniez wprowadzona cene, jezeli to nowy produkt
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"], ostateczna_nazwa, ilosc, cena_nowego
                )
                st.success(f"Sukces: Przyjeto {ilosc} szt. towaru '{ostateczna_nazwa}'!")
            elif rodzaj_operacji == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"], ostateczna_nazwa, ilosc
                )
                st.success(f"Sukces: Wydano {ilosc} szt. towaru '{ostateczna_nazwa}'!")
        except ValueError as e:
            st.error(str(e))

st.subheader("🔍 Przeglad i Filtrowanie Stanow")
fraza_szukana = st.text_input("Wpisz nazwe szukanego towaru:", "")
ukryj_zerowe = st.checkbox("Ukryj pozycje o stanie zerowym (0 sztuk)", value=False)

df_widok = st.session_state["towary"].copy()

if fraza_szukana:
    df_widok = df_widok[df_widok["nazwa"].str.contains(fraza_szukana, case=False)]

if ukryj_zerowe:
    df_widok = df_widok[df_widok["liczba"] > 0]

# Formatujemy wyswietlanie cen dodajac symbol waluty
df_wyswietlany = df_widok.copy()
# Zmiana formatowania ceny dla czytelnosci w tabeli
df_wyswietlany["cena"] = df_wyswietlany["cena"].map("{:.2f} PLN".format)

st.dataframe(df_wyswietlany, use_container_width=True, hide_index=True)
"""

with open("app.py", "w", encoding="utf-8") as f:
    f.write(app_z_cenami.strip())
    f.flush()
    os.fsync(f.fileno())

print("Pliki zaktualizowane pomyslnie! Mozesz teraz przetestowac ceny w Streamlicie.")
