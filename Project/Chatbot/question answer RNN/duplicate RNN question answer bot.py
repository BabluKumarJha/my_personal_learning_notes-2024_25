# 🛠️ Imports
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader

# 📚 Load Dataset
# df = pd.read_csv("100_Unique_QA_Dataset.csv")
df = pd.read_csv("questions answers.csv")
df = df.drop_duplicates().rename(columns={"Question": "question", "Answer": "answer"})

# 🪓 Tokenizer and Vocabulary Builder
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

df.apply(build_vocab, axis=1)

# 🔢 Text to Index Conversion
def text_to_indices(text, vocab):
    return [vocab.get(token, vocab['<UNK>']) for token in tokenize(text)]

# 🧸 Custom Dataset
class QADataset(Dataset):
    def __init__(self, df, vocab):
        self.df = df
        self.vocab = vocab

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        q = self.df.iloc[idx]['question']
        a = self.df.iloc[idx]['answer']
        q_ids = text_to_indices(q, self.vocab)
        a_ids = text_to_indices(a, self.vocab)

        if not a_ids:
            a_ids = [vocab['<UNK>']]  # fallback label

        return torch.tensor(q_ids, dtype=torch.long), torch.tensor([a_ids[0]], dtype=torch.long)

# 🧵 Dataloader
dataset = QADataset(df, vocab)
dataloader = DataLoader(dataset, batch_size=1, shuffle=True)

# 🧠 Simple RNN Model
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

# 🚀 Train Loop
model = SimpleRNN(len(vocab))
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.002)

epochs = 120
for epoch in range(epochs):
    total_loss = 0
    for i, (q, a) in enumerate(dataloader):
        optimizer.zero_grad()
        output = model(q)                # shape: [1, vocab_size]
        target = a.view(-1)              # shape: [1]
        loss = criterion(output, target)
        loss.backward()
        optimizer.step()
        total_loss += loss.item()
    print(f"Epoch {epoch+1} | Loss: {total_loss:.4f}")
