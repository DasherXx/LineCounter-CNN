import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import pandas as pd
import cv2
import os
import numpy as np

# 1. Ładowanie Twoich danych
class LineDataset(Dataset):
    def __init__(self, csv_file, img_dir):
        self.data = pd.read_csv(csv_file)
        self.img_dir = img_dir

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        # Pobieramy nazwę pliku z pierwszej kolumny i liczbę linii z drugiej
        img_name = os.path.join(self.img_dir, self.data.iloc[idx, 0])
        image = cv2.imread(img_name, cv2.IMREAD_GRAYSCALE)
        
        # Konwersja na format akceptowany przez AI (float32 i normalizacja)
        image = image.astype(np.float32) / 255.0
        image = np.expand_dims(image, axis=0) # Dodajemy wymiar kanału
        
        label = np.array([self.data.iloc[idx, 1]], dtype=np.float32)
        return torch.from_numpy(image), torch.from_numpy(label)

# 2. Prosta sieć neuronowa dopasowana do 320x240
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

# 3. Główna pętla programu
if __name__ == "__main__":
    # Ustawienia
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dataset = LineDataset(csv_file='labels.csv', img_dir='dataset')
    train_loader = DataLoader(dataset, batch_size=8, shuffle=True)

    model = LineCounterNet().to(device)
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    print(f"Rozpoczynam trening na {device}...")

    for epoch in range(30): # Na początek 10 epok
        running_loss = 0.0
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)

            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item()

        print(f"Epoka {epoch+1}, Strata (Loss): {running_loss/len(train_loader):.4f}")

    # Zapisanie gotowego modelu
    torch.save(model.state_dict(), "model_linii.pth")
    print("Model został zapisany jako model_linii.pth")