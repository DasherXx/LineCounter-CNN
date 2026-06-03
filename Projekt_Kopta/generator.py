import cv2
import numpy as np
import random
import os
import csv

# --- KONFIGURACJA ---
ILOSC_OBRAZOW = 5000       
SZEROKOSC = 320            # Twoja nowa szerokość
WYSOKOSC = 240             # Twoja nowa wysokość
FOLDER_DANYCH = "dataset"  
PLIK_CSV = "labels.csv"    

if not os.path.exists(FOLDER_DANYCH):
    os.makedirs(FOLDER_DANYCH)

def dodaj_szum_sol_pieprz(img, poziom=0.01):
    """Dodaje czarne i białe kropki (szum)."""
    output = img.copy()
    # Pieprz (czarne kropki)
    num_pepper = np.ceil(poziom * img.size * 0.5)
    coords = [np.random.randint(0, i - 1, int(num_pepper)) for i in img.shape]
    output[tuple(coords)] = 0
    # Sól (białe kropki - mogą 'przecinać' czarne linie)
    num_salt = np.ceil(poziom * img.size * 0.5)
    coords = [np.random.randint(0, i - 1, int(num_salt)) for i in img.shape]
    output[tuple(coords)] = 255
    return output

print(f"Generowanie {ILOSC_OBRAZOW} obrazów {SZEROKOSC}x{WYSOKOSC}...")

with open(PLIK_CSV, mode='w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["filename", "label"])

    for i in range(ILOSC_OBRAZOW):
        # 1. Białe tło (255) o wymiarach Wysokość x Szerokość
        img = np.full((WYSOKOSC, SZEROKOSC), 255, dtype=np.uint8)
        
        liczba_linii = random.randint(1, 15)
        
        for _ in range(liczba_linii):
            # 2. Losujemy punkty z marginesem, żeby linie nie 'uciekały' poza kadr
            p1 = (random.randint(10, SZEROKOSC-10), random.randint(10, WYSOKOSC-10))
            p2 = (random.randint(10, SZEROKOSC-10), random.randint(10, WYSOKOSC-10))
            
            grubosc = random.randint(2, 5)
            # 3. Rysujemy czarną linię (0)
            cv2.line(img, p1, p2, 0, grubosc)

        # 4. Nakładamy szum
        img = dodaj_szum_sol_pieprz(img, poziom=0.01)

        # 5. Zapis
        nazwa_pliku = f"img_{i:04d}.png"
        sciezka = os.path.join(FOLDER_DANYCH, nazwa_pliku)
        cv2.imwrite(sciezka, img)
        writer.writerow([nazwa_pliku, liczba_linii])

print("Gotowe! Możemy przechodzić do budowy sieci.")