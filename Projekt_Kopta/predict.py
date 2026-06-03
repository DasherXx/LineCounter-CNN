import os

import cv2

from model_utils import MODEL_PATH, load_gray_image, load_model, predict_line_count


def run_prediction(image_path, model_path=MODEL_PATH):
    if not os.path.exists(image_path):
        print(f"Błąd: Nie znaleziono obrazu {image_path}")
        return
    if not os.path.exists(model_path):
        print(f"Błąd: Nie znaleziono pliku modelu {model_path}. Uruchom najpierw train.py!")
        return

    model, device = load_model(model_path)
    if model is None:
        print(f"Błąd: Nie udało się załadować modelu z {model_path}.")
        return

    gray_img = load_gray_image(image_path)
    predicted_count = predict_line_count(model, gray_img, device)

    print(f"\nPlik: {image_path}")
    print(f"Przewidywana liczba linii: {predicted_count:.2f}")
    print(f"Po zaokrągleniu: {round(predicted_count)}")

    preview = cv2.cvtColor(gray_img, cv2.COLOR_GRAY2BGR)
    result_text = f"Predykcja: {predicted_count:.2f} (ok. {round(predicted_count)})"
    cv2.putText(preview, result_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    cv2.imshow("Test Modelu", preview)
    print("\nNaciśnij dowolny klawisz na obrazku, aby zamknąć...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    print("--- INTERFEJS PREDYKCJI LINII ---")
    print("Wpisz numer zdjęcia (np. 5, 123) lub 'q', aby wyjsc.")

    while True:
        user_input = input("\nPodaj numer zdjecia: ")

        if user_input.lower() in ["q", "wyjdz", "exit"]:
            print("Zamykanie programu...")
            break

        try:
            numer_foto = int(user_input)
            nazwa_pliku = f"img_{numer_foto:04d}.png"
            sciezka = os.path.join("dataset", nazwa_pliku)

            if os.path.exists(sciezka):
                run_prediction(sciezka)
            else:
                print(f"Błąd: Plik {nazwa_pliku} nie istnieje w folderze dataset!")

        except ValueError:
            print("Błąd: Podaj poprawny numer lub literę 'q', aby wyjść.")
