# 🖊️ Licznik Linii AI — LineCounterNet

System automatycznego zliczania odcinków linii na obrazach cyfrowych z wykorzystaniem konwolucyjnych sieci neuronowych (CNN).

Projekt zrealizowany w ramach pracy inżynierskiej na kierunku Informatyka,  
Małopolska Uczelnia Państwowa im. Rotmistrza Witolda Pileckiego w Oświęcimiu.

---

## Opis projektu

System rozwiązuje problem regresji wizyjnej — na podstawie obrazu wejściowego model zwraca liczbę odcinków linii widocznych na obrazie. Model został wytrenowany na 5000 syntetycznych obrazach i osiągnął końcową wartość funkcji straty MSE wynoszącą **0,33**.

Kluczowe właściwości systemu:
- poprawna interpretacja **przecięć linii** (np. kształt „X" = 2 odcinki)
- odporność na **szum typu „sól i pieprz"**
- obsługa linii o zmiennej grubości (2–5 pikseli)
- predykcja w czasie poniżej **100 ms**

---

## Struktura projektu

```
SI_Projekt_KoptaMarcin/
│
├── generator.py        # generowanie syntetycznego zbioru danych treningowych
├── model_utils.py      # definicja architektury LineCounterNet + funkcje pomocnicze
├── train.py            # trening modelu i zapis wag
├── predict.py          # predykcja z wiersza poleceń (tryb interaktywny)
├── app.py              # interfejs webowy Streamlit
│
├── dataset/            # folder generowany przez generator.py (5000 obrazów PNG)
├── labels.csv          # etykiety zbioru treningowego (generowane automatycznie)
└── model_linii.pth     # wagi wytrenowanej sieci (generowane przez train.py)
```

---

## Wymagania

- Python 3.10 lub nowszy
- opcjonalnie: karta graficzna NVIDIA z obsługą CUDA 11.8+ (przyspiesza trening)

---

## Instalacja

Zainstaluj wszystkie wymagane biblioteki jednym poleceniem:

```bash
pip install torch torchvision opencv-python streamlit pandas numpy
```

Dla wersji PyTorch z obsługą GPU odwiedź: https://pytorch.org/get-started

---

## Uruchomienie

Kroki należy wykonać **w kolejności**:

### Krok 1 — Generowanie danych treningowych

```bash
python generator.py
```

Tworzy folder `dataset/` z 5000 obrazami PNG oraz plik `labels.csv` z etykietami.  
Operacja jednorazowa — nie trzeba powtarzać przy kolejnych uruchomieniach.

### Krok 2 — Trening modelu

```bash
python train.py
```

Uruchamia proces uczenia przez 100 epok z optymalizatorem Adam i funkcją straty MSE.  
Na bieżąco wyświetla wartość straty w konsoli. Po zakończeniu zapisuje plik `model_linii.pth`.

### Krok 3 — Uruchomienie aplikacji webowej

```bash
streamlit run app.py
```

Otwórz przeglądarkę i przejdź pod adres: **http://localhost:8501**  
Wczytaj obraz PNG lub JPG — aplikacja wyświetli wynik predykcji oraz wartość zaokrągloną.

---

## Testowanie z wiersza poleceń

```bash
python predict.py
```

Tryb interaktywny — wpisz numer zdjęcia z folderu `dataset/` (np. `18`),  
aby zobaczyć wynik predykcji i podgląd obrazu. Wpisz `q` aby zakończyć.

---

## Technologie

| Technologia | Zastosowanie |
|-------------|-------------|
| Python 3.10+ | język programowania |
| PyTorch | definicja i trening sieci neuronowej |
| OpenCV | generowanie i przetwarzanie obrazów |
| Streamlit | interfejs webowy |
| Pandas | obsługa pliku labels.csv |
| NumPy | operacje macierzowe |
| NVIDIA CUDA | akceleracja GPU podczas treningu |

---

## Wyniki

| Epoka | MSE |
|-------|-----|
| 1 | 5,96 |
| 20 | 0,97 |
| 50 | 0,44 |
| 100 | **0,33** |

Przykład predykcji: obraz z 4 odcinkami (w tym 2 przecięcia) → wynik **4,31** → zaokrąglone **4** ✅

---

## Autor

**Marcin Kopta** — nr albumu 9492  
Promotor: mgr inż. Artur Pelo  
Małopolska Uczelnia Państwowa im. Rotmistrza Witolda Pileckiego w Oświęcimiu, 2026