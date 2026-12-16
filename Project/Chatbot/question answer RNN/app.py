import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Dataset
import streamlit as st

# Load data
df = pd.read_csv("questions answers.csv")
# st.write(df.head())

df1 = df.drop_duplicates(keep = 'first')
# st.write(df1)

vocab = {'<UNK>': 0}
class SimpleRNN(nn.Module):
    def __init__(self, vocab_size):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, 50)
        self.rnn = nn.RNN(50, 64, batch_first=True)
        self.fc = nn.Linear(64, vocab_size)

    def forward(self, x):
        x = self.embedding(x)
        _, hn = self.rnn(x)
        return self.fc(hn.squeeze(0))


model = SimpleRNN(len(vocab))
model = torch.load("rnn_model.pth", encoding="ascii", weights_only=False)
print(model)

# Define required function.
def tokenize(text):
    if isinstance(text, (int, float)):
        text = str(text)
    else:
        text = text.replace("'", '').replace("?", '').lower()
    return text.split()


vocab = {'<UNK>': 0}
def build_vocab(row):
    tokens = tokenize(row['question']) + tokenize(row['answer'])
    for token in tokens:
        if token not in vocab:
            vocab[token] = len(vocab)


df1 = df1.apply(build_vocab, axis=1)





#  Text to Index Conversion
def text_to_indices(text, vocab):
    return [vocab.get(token, vocab['<UNK>']) for token in tokenize(text)]




def predict(model, question, threshold=0.5):
    # Convert question to numbers
    numerical_question = text_to_indices(question, vocab)

    # Create tensor
    question_tensor = torch.tensor(numerical_question, dtype=torch.long).unsqueeze(0)

    # Inference
    output = model(question_tensor)

    # Logits → probabilities
    probs = torch.nn.functional.softmax(output, dim=1)

    # Find highest probability and class index
    value, index = torch.max(probs, dim=1)

    if value.item() < threshold:
        print("I don't know")

    predicted_token = list(vocab.keys())[index.item()]
    return (predicted_token.capitalize())

# Check accuracy
def calculate_accuracy(model, dataloader):
    correct = 0
    total = 0
    model.eval()  # set model to evaluation mode

    with torch.no_grad():
        for question, answer in dataloader:
            output = model(question)  # shape: [1, vocab_size]
            predicted = torch.argmax(output, dim=1)
            total += answer.size(0)
            correct += (predicted == answer.view(-1)).sum().item()

    return correct / total



#  Custom Dataset
class QADataset(Dataset):
    def __init__(self, df, vocab):
        self.df = df
        self.vocab = vocab

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        question = self.df.iloc[idx]['question']
        answer = self.df.iloc[idx]['answer']
        question_idx = text_to_indices(question, self.vocab)
        answer_idx = text_to_indices(answer, self.vocab)

        if not answer_idx:
            answer_idx = [vocab['<UNK>']]  # fallback label

        return torch.tensor(question_idx, dtype=torch.long), torch.tensor([answer_idx[0]], dtype=torch.long)



dataset = QADataset(df, vocab)
dataloader = DataLoader(dataset, batch_size=1, shuffle=True)


print(predict(model, "what is the capital of India?"))

print(len(vocab))

st.header('Basics Question Answer')
st.title('Question and Answer Bot')
user_input = st.text_input("Enter your question")
# st.write(user_input)
if st.button('Predict'):
    st.write(predict(model, user_input))
    # accuracy = calculate_accuracy(model, dataloader)
    # st.write(f"Model Accuracy: {accuracy*100:.2f}%")
