import torch
import torch.nn as nn
import cv2
import numpy as np
import os

# 1. Definicja architektury (musi być identyczna jak w train.py)
class LineCounterNet(nn.Module):
    def __init__(self):
        super(LineCounterNet, self).__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(),
            nn.MaxPool2d(2), # 120x160
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(),
            nn.MaxPool2d(2), # 60x80
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(),
            nn.MaxPool2d(2)  # 30x40
        )
        self.regressor = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64 * 30 * 40, 128),
            nn.ReLU(),
            nn.Linear(128, 1)
        )

    def forward(self, x):
        return self.regressor(self.features(x))

def run_prediction(image_path, model_path="model_linii.pth"):
    # Sprawdzenie czy pliki istnieją
    if not os.path.exists(image_path):
        print(f"Błąd: Nie znaleziono obrazu {image_path}")
        return
    if not os.path.exists(model_path):
        print(f"Błąd: Nie znaleziono pliku modelu {model_path}. Uruchom najpierw train.py!")
        return

    # 2. Załadowanie modelu i wag
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = LineCounterNet().to(device)
    model.load_state_dict(torch.load(model_path, map_location=device))
    model.eval()

    # 3. Przygotowanie obrazu
    original_img = cv2.imread(image_path)
    gray_img = cv2.cvtColor(original_img, cv2.COLOR_BGR2GRAY)
    
    # Normalizacja identyczna jak w treningu
    input_tensor = gray_img.astype(np.float32) / 255.0
    input_tensor = torch.from_numpy(input_tensor).unsqueeze(0).unsqueeze(0).to(device)

    # 4. Wykonanie predykcji
    with torch.no_grad():
        prediction = model(input_tensor)
        predicted_count = prediction.item()

    # 5. Wyświetlenie wyników
    print(f"\nPlik: {image_path}")
    print(f"Przewidywana liczba linii: {predicted_count:.2f}")
    print(f"Po zaokrągleniu: {round(predicted_count)}")

    # Opcjonalne: Wyświetlenie okna z obrazkiem
    result_text = f"Predykcja: {predicted_count:.2f} (ok. {round(predicted_count)})"
    cv2.putText(original_img, result_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    cv2.imshow("Test Modelu", original_img)
    print("\nNaciśnij dowolny klawisz na obrazku, aby zamknąć...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # Możesz tu wpisać konkretną nazwę pliku z Twojego folderu dataset
    # Na przykład: "dataset/img_0005.png"
    sciezka_do_testu = "dataset/img_0015.png" 
    
    run_prediction(sciezka_do_testu)