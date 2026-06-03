import os

import cv2
import numpy as np
import torch
import torch.nn as nn

IMG_WIDTH = 320
IMG_HEIGHT = 240
MODEL_PATH = "model_linii.pth"


class LineCounterNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(128, 128, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((10, 10)),
        )
        self.regressor = nn.Sequential(
            nn.Flatten(),
            nn.Linear(128 * 10 * 10, 256),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(256, 1),
        )

    def forward(self, x):
        return self.regressor(self.features(x))


def prepare_gray_array(gray: np.ndarray) -> np.ndarray:
    if gray.ndim == 3:
        gray = cv2.cvtColor(gray, cv2.COLOR_BGR2GRAY)
    if gray.shape != (IMG_HEIGHT, IMG_WIDTH):
        gray = cv2.resize(gray, (IMG_WIDTH, IMG_HEIGHT))
    return gray


def load_gray_image(path: str) -> np.ndarray:
    gray = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if gray is None:
        raise FileNotFoundError(f"Nie znaleziono pliku: {path}")
    return prepare_gray_array(gray)


def image_to_tensor(gray: np.ndarray, device: torch.device) -> torch.Tensor:
    tensor = gray.astype(np.float32) / 255.0
    return torch.from_numpy(tensor).unsqueeze(0).unsqueeze(0).to(device)


def load_model(model_path: str = MODEL_PATH):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    if not os.path.exists(model_path):
        return None, device
    model = LineCounterNet().to(device)
    model.load_state_dict(torch.load(model_path, map_location=device, weights_only=True))
    model.eval()
    return model, device


def predict_line_count(model: LineCounterNet, gray: np.ndarray, device: torch.device) -> float:
    gray = prepare_gray_array(gray)
    input_tensor = image_to_tensor(gray, device)
    with torch.no_grad():
        return model(input_tensor).item()
