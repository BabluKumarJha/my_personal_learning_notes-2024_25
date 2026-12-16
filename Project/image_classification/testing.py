import numpy as np
import pandas as pd
import torch
import torchvision
import torchvision.transforms as transforms
import torchvision.models as models
import torch.optim as optim
import torch.nn.functional as F
import matplotlib.pyplot as plt
import torch.nn as nn
from PIL import Image
import torchvision.transforms.functional as TF
from pathlib import Path
from typing import List

# Device agnostic
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# Training transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))
])

# Prediction helper
def pred_and_plot_image(model: torch.nn.Module,
                        image_path: str,
                        class_names: List[str] = None,
                        transform=None,
                        device=device):
    # Load image
    pil_image = Image.open(image_path).convert("RGB")

    # Apply transform
    if transform:
        target_image = transform(pil_image)
    else:
        target_image = TF.to_tensor(pil_image)

    # Add batch dimension
    target_image = target_image.unsqueeze(0).to(device)

    # Model to device & eval mode
    model.to(device)
    model.eval()

    with torch.inference_mode():
        target_image_pred = model(target_image)
        target_image_pred_probs = torch.softmax(target_image_pred, dim=1)
        target_image_pred_label = torch.argmax(target_image_pred_probs, dim=1).item()

    plt.imshow(pil_image)
    if class_names:
        title = f'Pred: {class_names[target_image_pred_label]} | Prob: {target_image_pred_probs.max().item():.3f}'
    else:
        title = f'Pred: {target_image_pred_label} | Prob: {target_image_pred_probs.max().item():.3f}'
    plt.title(title)
    plt.axis('off')
    plt.show()

# Training step
def train_step(model, dataloader, loss_fn, optimizer):
    model.train()
    train_loss, train_acc = 0.0, 0.0
    for batch, (X, y) in enumerate(dataloader):
        X, y = X.to(device), y.to(device)
        y_pred = model(X)
        loss = loss_fn(y_pred, y)
        train_loss += loss.item()
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        y_pred_class = torch.argmax(torch.softmax(y_pred, dim=1), dim=1)
        train_acc += (y_pred_class == y).sum().item() / len(y_pred)
    return train_loss / len(dataloader), train_acc / len(dataloader)

# Test step
def test_step(model, dataloader, loss_fn):
    model.eval()
    test_loss, test_acc = 0.0, 0.0
    with torch.inference_mode():
        for batch, (X, y) in enumerate(dataloader):
            X, y = X.to(device), y.to(device)
            test_pred_logits = model(X)
            loss = loss_fn(test_pred_logits, y)
            test_loss += loss.item()
            test_pred_labels = test_pred_logits.argmax(dim=1)
            test_acc += (test_pred_labels == y).sum().item() / len(test_pred_labels)
    return test_loss / len(dataloader), test_acc / len(dataloader)

if __name__ == "__main__":
    # Paths
    train_dir = Path('seg_train')
    test_dir = Path('seg_test')

    # Datasets
    train_data = torchvision.datasets.ImageFolder(root=train_dir, transform=transform)
    test_data = torchvision.datasets.ImageFolder(root=test_dir, transform=transform)

    # Dataloaders (set num_workers=0 for safety)
    train_loader = torch.utils.data.DataLoader(train_data, batch_size=32, shuffle=True, num_workers=0)
    test_loader = torch.utils.data.DataLoader(test_data, batch_size=32, shuffle=False, num_workers=0)

    # Model
    model = models.resnet18(pretrained=True)
    for param in model.parameters():
        param.requires_grad = False
    model.fc = nn.Linear(model.fc.in_features, len(train_data.classes))
    model = model.to(device)

    # Loss & optimizer
    loss_fn = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.fc.parameters(), lr=0.001)

    # Training loop
    epochs = 5
    for epoch in range(epochs):
        train_loss, train_acc = train_step(model, train_loader, loss_fn, optimizer)
        test_loss, test_acc = test_step(model, test_loader, loss_fn)
        print(f"Epoch {epoch+1}/{epochs} | Train Acc: {train_acc:.4f} | Test Acc: {test_acc:.4f}")

    # Example prediction
    example_image = list(test_dir.glob("*/*.jpg"))[0]
    pred_and_plot_image(model, example_image, class_names=train_data.classes, transform=transform, device=device)
