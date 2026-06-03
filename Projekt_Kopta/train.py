import os

import cv2
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, Dataset

from model_utils import LineCounterNet, prepare_gray_array

# --- DATASET ---
class LineDataset(Dataset):
    def __init__(self, csv_file, img_dir):
        self.data = pd.read_csv(csv_file)
        self.img_dir = img_dir

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        img_name = self.data.iloc[idx, 0]
        img_path = os.path.join(self.img_dir, img_name)
        image = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        
        if image is None:
            raise FileNotFoundError(f"Nie znaleziono pliku: {img_path}")

        image = prepare_gray_array(image)
        label = float(self.data.iloc[idx, 1])

        image = image.astype(np.float32) / 255.0
        image = torch.from_numpy(image).unsqueeze(0)
        label = torch.tensor([label], dtype=torch.float32)
        
        return image, label

# --- TRENING ---
if __name__ == "__main__":
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dataset = LineDataset(csv_file='labels.csv', img_dir='dataset')
    train_loader = DataLoader(dataset, batch_size=32, shuffle=True)

    model = LineCounterNet().to(device)
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.0005)

    print(f"Trening na nowych danych (grubość 2-5px) na {device}...")

    for epoch in range(100):
        model.train()
        running_loss = 0.0
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item()
        
        print(f"Epoka {epoch+1}/100, Loss: {running_loss/len(train_loader):.4f}")

    torch.save(model.state_dict(), "model_linii.pth")
    print("Model gotowy!")