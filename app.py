app_code = """
import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony Streamlit
st.set_page_config(page_title="System Magazynowy", layout="centered")
st.title("☕ System Magazynu Kawy i Herbaty")

# 1. Inicjalizacja stanu sesji - uruchamia się tylko raz przy starcie sesji
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# 2. Formularz transakcyjny do przyjmowania i wydawania towarów
st.subheader("🔄 Rejestracja Operacji Magazynowej")

with st.form(key="formularz_magazynu", clear_on_submit=False):
    lista_aktualnych = st.session_state["towary"]["nazwa"].tolist()
    
    wybor_towaru = st.selectbox("Wybierz istniejący towar:", ["-- Nowy towar --"] + lista_aktualnych)
    wpisany_nowy_towar = st.text_input("Lub wpisz nazwę nowego towaru (tylko do przyjęć):", "")
    
    ostateczna_nazwa = wpisany_nowy_towar.strip() if wybor_towaru == "-- Nowy towar --" else wybor_towaru
    ilosc = st.number_input("Określ ilość (min. 1):", min_value=1, step=1, value=1)
    rodzaj_operacji = st.radio("Typ operacji:", ["Przyjęcie", "Wydanie"])
    
    przycisk_zatwierdz = st.form_submit_button("Zatwierdź")

# Obsługa zdarzenia zatwierdzenia formularza
if przycisk_zatwierdz:
    if not ostateczna_nazwa or ostateczna_nazwa == "-- Nowy towar --":
        st.error("Błąd: Nie wskazano ani nie wpisano żadnego towaru!")
    else:
        try:
            if rodzaj_operacji == "Przyjęcie":
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"], ostateczna_nazwa, ilosc
                )
                st.success(f"Sukces: Przyjęto {ilosc} szt. towaru '{ostateczna_nazwa}'!")
            elif rodzaj_operacji == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"], ostateczna_nazwa, ilosc
                )
                st.success(f"Sukces: Wydano {ilosc} szt. towaru '{ostateczna_nazwa}'!")
        except ValueError as e:
            st.error(str(e))

# 3. DODATKOWA FUNKCJA: Wyszukiwarka z filtrem ukrywania zerowych stanów
st.subheader("🔍 Przegląd i Filtrowanie Stanów")
fraza_szukana = st.text_input("Wpisz nazwę szukanego towaru:", "")
ukryj_zerowe = st.checkbox("Ukryj pozycje o stanie zerowym (0 sztuk)", value=False)

# Tworzenie tymczasowego widoku tabeli do filtrowania
df_widok = st.session_state["towary"].copy()

if fraza_szukana:
    df_widok = df_widok[df_widok["nazwa"].str.contains(fraza_szukana, case=False)]

if ukryj_zerowe:
    df_widok = df_widok[df_widok["liczba"] > 0]

# Prezentacja danych
st.dataframe(df_widok, use_container_width=True, hide_index=True)
"""

with open("app.py", "w", encoding="utf-8") as f:
    f.write(app_code.strip())
print("Plik app.py został pomyślnie utworzony.")
