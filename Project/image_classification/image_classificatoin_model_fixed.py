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
from tensorboard.plugins.image.summary import image


# Device Agnostic code
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
device

# transform image
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Resize((224,224)),
    transforms.Normalize((0.5,0.5,0.5),(0.5,0.5,0.5))
])

from pathlib import Path

if __name__ == '__main__':
    train_dir = Path('seg_train')
    test_dir = Path('seg_test')
    train_dir, test_dir

    image_path_list = list(train_dir.glob('*/*.JPG')) # unpack image
    image_path_list

    from PIL import Image
    import random
    random_image_path = random.choice(image_path_list)
    image_class = random_image_path.parent.stem
    img = Image.open(random_image_path)
    print(image_class)
    print(img)

    image_as_array = np.asarray(img)

    image_as_array

    plt.imshow(image_as_array)

    plt.imshow(image_as_array)
    plt.xlabel(image_class)
    plt.show()

    plt.imshow(image_as_array)
    plt.xlabel(image_class)
    plt.title(image_as_array.shape)
    plt.show()

    print(transform(img).shape)

    print(transform(img).dtype)


    def plot_transformed_images(image_path: list, transform, n = 3, seed = None):
        if seed:
            random.seed(seed)
        random_image_path = random.sample(image_path, k=n)
        for train_dir in random_image_path:

            with Image.open(train_dir) as f:
                plt.figure(figsize=(12,7))
                fig, ax = plt.subplots(nrows = 1, ncols = 2)
                ax[0].imshow(f)
                ax[0].set_title('Original image')
                ax[0].axis(False)

                transformed_image = transform(f).permute(1,2,0)
                ax[1].imshow(transformed_image)
                ax[1].set_title('Transformed Images')
                ax[1].axis(False)

                fig.suptitle(f'class {image_class}')

    plot_transformed_images(image_path = image_path_list,
                            transform= transform,
                            n = 3,
                            seed = 42)

    from torchvision import datasets
    train_data = datasets.ImageFolder(
        root = train_dir,
        transform = transform,
        target_transform = None)

    test_data = datasets.ImageFolder(
        root = test_dir,
        transform = transform,
    )

    print(train_data, test_data)

    print(train_data.samples[0], test_data.samples[0])

    print(train_dir, test_dir)

    class_names = train_data.classes # extract class name. generally class name is folder namel.
    print(class_names)

    class_dict = train_data.class_to_idx
    print(class_dict)

    len(train_data), len(test_data)

    print(train_data.samples[0])

    img, label = train_data[0][0], train_data[0][1] # extract image and their label

    print(img.shape)
    print('image', img)
    print(label)

    print(img.shape) # check image shape, image shape generally color_channels, height and weight.

    permuted_img = img.permute(1,2,0) # matplotlib taking color_channels last so we use permute function.
    print(permuted_img.shape)

    print("Original shape: ", img.shape)
    print("Permuted Image: ",permuted_img.shape)

    plt.imshow(permuted_img)
    plt.show()

    import os
    os.cpu_count()

    # create Dataloader
    from torch.utils.data import DataLoader

    batch_size = 64
    train_dataloader = DataLoader(train_data, batch_size = batch_size, shuffle = True, num_workers = os.cpu_count())

    test_dataloader = DataLoader(test_data, batch_size = batch_size, shuffle = False, num_workers = os.cpu_count())

    print(train_dataloader, test_dataloader)

    img, label  = next(iter(train_dataloader))
    print(img, label)

    train_augmented = transforms.Compose(
        [
            transforms.Resize((224,224)),
            transforms.ToTensor(),
            transforms.TrivialAugmentWide(num_magnitude_bins=31),

        ]
    )

    test_augmented = transforms.Compose(
        [
            transforms.Resize((224,224)),
            transforms.ToTensor(),
        ]
    )

    print(train_augmented,  test_augmented)

    plot_transformed_images(image_path = image_path_list,transform= train_augmented,
                            n = 3,
                            seed = None)

    simple_transform = transforms.Compose(
        [
            transforms.Resize((224,224)),
            transforms.ToTensor(),
        ]
    )

    train_data_simple = datasets.ImageFolder(
        root = train_dir,
        transform = simple_transform
    )
    test_data_simple = datasets.ImageFolder(
        root = test_dir,
        transform = simple_transform
    )


    import os
    batch_size = 32
    num_workers = os.cpu_count()

    train_dataloader_simple = DataLoader(train_data_simple,
                                  batch_size = batch_size,
                                  shuffle = True,
                                  num_workers = num_workers)

    test_dataloader_simple = DataLoader(test_data_simple,
                                 batch_size = batch_size,
                                 num_workers = num_workers,
                                 shuffle = False)

class CNN(nn.Module):
    def __init__(self, input_shape: int,
                 hidden_units: int,
                 output_shape: int) -> None:
        super().__init__()
        self.conv_block_1 = nn.Sequential(
            nn.Conv2d(in_channels = input_shape,
                      out_channels = hidden_units,
                      kernel_size = 3,
                      stride = 1,
                      padding = 1),
            nn.ReLU(),
            nn.Dropout(0.2), # Model is overfitting in testing  that's why using dropout layer.

            nn.Conv2d(in_channels = hidden_units,
                      out_channels = hidden_units,
                      kernel_size = 3,
                      stride = 1,
                      padding  = 1),
            nn.ReLU(),
            nn.MaxPool2d(
                kernel_size = 2,
                stride = 2
            ),
            nn.Dropout(0.25)
        )
        self.conv_block_2 = nn.Sequential(
            nn.Conv2d(in_channels = hidden_units,
                      out_channels = hidden_units,
                      kernel_size = 3,
                      stride = 1,
                      padding = 1),
            nn.ReLU(),
            nn.Dropout(0.25),

            nn.Conv2d(in_channels = hidden_units,
                      out_channels = hidden_units,
                      kernel_size = 3,
                      stride = 1,
                      padding = 1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size = 2,
                         stride = 2),
            nn.Dropout(0.25))

        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Dropout(0.25),
            nn.Linear(in_features = hidden_units *56*56 ,
                      out_features = output_shape)
        )

    def forward(self, x):
        x = self.conv_block_1(x)
        x = self.conv_block_2(x)
        x = self.classifier(x)


        return x


torch.manual_seed(42)
model = CNN(
    input_shape = 3,
    output_shape = len(class_names),
    hidden_units = 10
)
print(model)

image_batch, label_batch = next(iter(train_dataloader_simple))
print(image_batch.shape, label_batch.shape)

model(image_batch).to(device)

print(64*31360)

print(2560*6, 64*31360, 2560*6)

print(16*16*6*10)

print(2560/10)

print(16*16)

print(np.sqrt(3136))

img_batch, label_batch = next(iter(train_dataloader_simple))
img_single, label = img_batch[0].unsqueeze(dim = 0), label_batch[0]
print(img_single.shape)

print(label_batch.device)

model.eval()
with torch.inference_mode():
    pred = model(img_single).to(device)

print(pred.device)

import torchinfo
from torchinfo import summary

summary(model, input_size=[1,3, 224, 224])

def train_step(
        model: torch.nn.Module,
        dataloader: torch.utils.data.DataLoader,
        loss_fn: torch.nn.Module,
        optimizer:torch.optim.Optimizer):
    model.train()
    train_loss, train_acc = 0.0,0.0

    for batch, (X,y) in  enumerate(dataloader):
        X,y = X.to(device), y.to(device)

        y_pred = model(X)
        loss = loss_fn(y_pred, y)
        train_loss += loss.item()
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        y_pred_class = torch.argmax(torch.softmax(y_pred, dim = 1), dim=1)
        train_acc += (y_pred_class == y).sum().item()/len(y_pred)


    train_loss = train_loss/len(dataloader)
    train_acc = train_acc/ len(dataloader)
    return train_loss, train_acc

def test_step(
        model: torch.nn.Module,
        dataloader: torch.utils.data.DataLoader,
        loss_fn: torch.nn.Module
):
    model.eval()
    test_loss, test_acc = 0.0,0.0

    with torch.inference_mode():
        for batch, (X,y) in enumerate(dataloader):
            X,y = X.to(device), y.to(device)

            test_pred_logits = model(X)

            loss = loss_fn(test_pred_logits, y)
            test_loss += loss.item()

            test_pred_labels = test_pred_logits.argmax(dim=1)
            test_acc += ((test_pred_labels ==y).sum().item()/len(test_pred_labels))

        test_loss = test_loss/len(dataloader)
        test_acc = test_acc/(len(dataloader))
        return test_loss, test_acc


from tqdm.auto import tqdm

def train(
        model: torch.nn.Module,
        train_dataloader: torch.utils.data.DataLoader,
        test_dataloader: torch.utils.data.DataLoader,
        optimizer: torch.optim.Optimizer,
        loss_fn: torch.nn.Module = nn.CrossEntropyLoss(),
        epochs: int=5,
        device = device):

    results = {
        "train_loss":[],
        "train_acc":[],
        "test_loss":[],
        "test_acc":[],
    }


    for epoch in tqdm(range(epochs)):
        train_loss, train_acc = train_step(
            model = model,
            dataloader = train_dataloader,
            loss_fn = loss_fn,
            optimizer = optimizer
        )

        test_loss, test_acc = test_step(
            model = model,
            dataloader = test_dataloader,
            loss_fn = loss_fn
        )

        print(f"Epoch: {epoch+1} | Train Loss: {train_loss:.4f} | Train Acc: {train_acc*100:.2f}% | Test loss: {test_loss:.4} | Test Acc {test_acc*100:.2f}%")

        results['train_loss'].append(train_loss)
        results['train_acc'].append(train_acc)
        results['test_loss'].append(test_loss)
        results['test_acc'].append(test_acc)
    return results

torch.manual_seed(42)
torch.cuda.manual_seed(42)

num_epochs  = 8
model = CNN(input_shape = 3,
            hidden_units = 10,
            output_shape = len(train_data.classes)).to(device)

loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(params = model.parameters(),
                             lr = 0.001)

from timeit import default_timer as timer
start_timer = timer()

model_results = train(model = model,
                        train_dataloader= train_dataloader_simple,
                        test_dataloader = test_dataloader_simple,
                        optimizer =  optimizer,
                        loss_fn = loss_fn,
                        epochs =num_epochs)

end_timer = timer()

print(f"Total training time: {end_timer - start_timer:.3f} seconds")

import inspect
print(inspect.signature(train))

model_results.keys()

from  typing import Dict, List

def  plot_loss_curves(results: Dict[str, List[float]]):
    "Plot the trainig loss and accuracy curve:"

    ## the values of loss.
    train_loss = results['train_loss']
    test_loss = results['test_loss']

    ## get the accuracy values
    train_acc = results['train_acc']
    test_acc = results['test_acc']

    ## Figure out hwo many epochs there were.
    epochs = range(len(results['train_loss']))

    # setup for graph.
    ## Plot the loss curve
    plt.figure(figsize=(15,8))
    plt.subplot(1,2,1)
    plt.plot(epochs, train_loss, label = "Train Loss")
    plt.plot(epochs, test_loss, label = "Test Loss")
    plt.title("Loss Curve")
    plt.xlabel("Epochs")
    plt.grid(True)
    plt.legend()

    ## plot for accuracy.
    plt.subplot(1,2,2)
    plt.plot(epochs, train_acc, label = "Train Accuracy")
    plt.plot(epochs, test_acc, label = "Test Accuracy")
    plt.title("Accuracy curvers")
    plt.xlabel("Epochs")
    plt.grid(True)
    plt.legend()


plot_loss_curves(model_results)

import pickle
with open('model_1.pkl','wb') as f:
    pickle.dump(model.state_dict(),f) #  store model parameter only. later  will sotre  whole model.

with open('model.pkl','wb') as f:
    pickle.dump(model,f)

with open('model.pkl','rb') as f:
    loaded_model = pickle.load(f)

print(loaded_model.state_dict)

with open('model_1.pkl','rb') as f:
    loaded_model_1 = pickle.load(f)

# image = "C:\\Users\\BKJST\\Desktop\\python\\Project\\image_classification\\seg_test\\mountain\\20181.jpg"

# image  = "C:\\Users\\BKJST\\Desktop\\python\\Project\\image_classification\\seg_test\\buildings\\20057.jpg"

image  = "C:\\Users\\BKJST\\Desktop\\python\\Project\\image_classification\\seg_train\\glacier\\10.jpg"
print(image)


pil_image = Image.open(image)

transform_image = transform(pil_image)
print(transform_image)

plt.imshow(pil_image)

plt.show()

from PIL import Image
import torchvision.transforms.functional as TF

def pred_and_plot_image(model: torch.nn.Module,
                        image_path: str,
                        class_names: list = None,
                        transform=None,
                        device=torch.device("cpu")):
    # Load image from path
    pil_image = Image.open(image_path).convert("RGB")

    # Apply the same transform as training
    if transform:
        target_image = transform(pil_image)
    else:
        target_image = TF.to_tensor(pil_image)

    # Add batch dimension
    target_image = target_image.unsqueeze(0).to(device)

    # Move model to device and set to eval mode
    model.to(device)
    model.eval()

    # Inference
    with torch.inference_mode():
        target_image_pred = model(target_image)
        target_image_pred_probs = torch.softmax(target_image_pred, dim=1)
        target_image_pred_label = torch.argmax(target_image_pred_probs, dim=1).item()

    # Plot the image
    plt.imshow(pil_image)
    if class_names:
        title = f'Pred: {class_names[target_image_pred_label]} | Prob: {target_image_pred_probs.max().item():.3f}'
    else:
        title = f'Pred: {target_image_pred_label} | Prob: {target_image_pred_probs.max().item():.3f}'
    plt.title(title)
    plt.axis('off')
    plt.show()


# pred_and_plot_image(model=model,
#                         image_path=image,
#                         class_names=class_names,
#                         transform = transform_image,
#                         device = device)

model.eval()
with torch.inference_mode():
    custom_image_pred = model(transform_image.unsqueeze(0).to(device))
print(custom_image_pred)

print(class_names)

custom_image_pred.max()

custom_image_pred_label = torch.argmax(custom_image_pred, dim=1)
print(custom_image_pred_label)

print(class_names[custom_image_pred_label])

from PIL import Image
import torchvision.transforms.functional as TF

def pred_and_plot_image(model: torch.nn.Module,
                        image_path: str,
                        class_names: List[str] = None,
                        transform=None,
                        device=torch.device("cpu")):
    # Load image as tensor
    target_image = torchvision.io.read_image(str(image_path)).type(torch.float32) / 255.0

    # Convert tensor to PIL Image (C, H, W → H, W, C)
    pil_image = TF.to_pil_image(target_image)

    # Apply transform if provided
    if transform:
        target_image = transform(pil_image)
    else:
        # If no transform, convert PIL back to tensor
        target_image = TF.to_tensor(pil_image)

    # Add batch dimension and move to device
    target_image = target_image.unsqueeze(0).to(device)

    # Move model to device and set to evaluation mode
    model.to(device)
    model.eval()

    # Inference
    with torch.inference_mode():
        target_image_pred = model(target_image)
        target_image_pred_probs = torch.softmax(target_image_pred, dim=1)
        target_image_pred_label = torch.argmax(target_image_pred_probs, dim=1).item()

    # Plot the image
    plt.imshow(pil_image)
    if class_names:
        title = f'Pred: {class_names[target_image_pred_label]} | Prob: {target_image_pred_probs.max().item():.3f}'
    else:
        title = f'Pred: {target_image_pred_label} | Prob: {target_image_pred_probs.max().item():.3f}'
    plt.title(title)
    plt.axis('off')
    plt.show()

image_path  = "C:\\Users\\BKJST\\Desktop\\python\\Project\\image_classification\\seg_train\\glacier\\57.jpg"
pred_and_plot_image(model=model,
                    image_path=image_path,
                    class_names=class_names,
                    transform=transform,
                    device=device)




