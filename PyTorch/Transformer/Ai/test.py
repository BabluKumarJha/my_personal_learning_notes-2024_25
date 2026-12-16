from collections import Counter
import torch
from torch import nn, optim
from torch.utils.data import Dataset, DataLoader

# Special tokens
PAD = "<PAD>"
SOS = "<SOS>"
EOS = "<EOS>"
UNK = "<UNK>"

# Vocabulary builder
def build_vocab(file_path, min_freq=1):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    tokens = [token for line in lines for token in line.lower().split()]
    counter = Counter(tokens)
    vocab = {PAD: 0, SOS: 1, EOS: 2, UNK: 3}
    for word, freq in counter.items():
        if freq >= min_freq and word not in vocab:
            vocab[word] = len(vocab)
    return vocab

# Sentence encoder
def encode_sentence(sentence, vocab, seq_len):
    tokens = sentence.lower().split()
    ids = [vocab.get(token, vocab[UNK]) for token in tokens]
    ids = [vocab[SOS]] + ids[:seq_len-2] + [vocab[EOS]]
    while len(ids) < seq_len:
        ids.append(vocab[PAD])
    return ids

# Custom dataset for next-sentence prediction
class ChatDataset(Dataset):
    def __init__(self, file_path, vocab, seq_len):
        with open(file_path, "r", encoding="utf-8") as f:
            self.lines = f.read().splitlines()
        self.vocab = vocab
        self.seq_len = seq_len

    def __len__(self):
        return len(self.lines) - 1

    def __getitem__(self, idx):
        src = encode_sentence(self.lines[idx], self.vocab, self.seq_len)
        tgt = encode_sentence(self.lines[idx + 1], self.vocab, self.seq_len)
        return torch.tensor(src), torch.tensor(tgt)

# Dummy transformer model (replace with full implementation later)
class SimpleTransformer(nn.Module):
    def __init__(self, vocab_size, d_model):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, d_model)
        self.linear = nn.Linear(d_model, vocab_size)

    def forward(self, src, tgt_input, src_mask, tgt_mask):
        x = self.embedding(tgt_input)
        return self.linear(x)

# Mask generator
def create_mask(seq):
    return (seq != 0).unsqueeze(1).unsqueeze(2)

# --- Training Setup ---
seq_len = 10
batch_size = 2
num_epochs = 30
d_model = 128
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Load vocab and dataset
vocab = build_vocab("data.txt")
vocab_size = len(vocab)
dataset = ChatDataset("data.txt", vocab, seq_len)
loader = DataLoader(dataset, batch_size=batch_size, shuffle=True)

# Initialize model and training components
model = SimpleTransformer(vocab_size, d_model).to(device)
optimizer = optim.Adam(model.parameters(), lr=0.001)
criterion = nn.CrossEntropyLoss(ignore_index=vocab[PAD])

# Training loop
for epoch in range(num_epochs):
    total_loss = 0
    for src, tgt in loader:
        src = src.to(device)
        tgt = tgt.to(device)

        tgt_input = tgt[:, :-1]      # exclude last token for input
        tgt_target = tgt[:, 1:]      # exclude first token for target

        src_mask = create_mask(src)
        tgt_mask = create_mask(tgt_input)

        output = model(src, tgt_input, src_mask, tgt_mask)  # output: [batch, seq-1, vocab_size]
        loss = criterion(output.view(-1, vocab_size), tgt_target.reshape(-1))

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total_loss += loss.item()

    print(f"Epoch {epoch+1}/{num_epochs}, Loss: {total_loss:.4f}")


def generate_reply(input_text, vocab, model, seq_len, device):
    model.eval()
    input_ids = encode_sentence(input_text, vocab, seq_len)
    input_tensor = torch.tensor(input_ids).unsqueeze(0).to(device)

    # Basic generation using model output (replace this with sampling for variety)
    with torch.no_grad():
        output = model(input_tensor, input_tensor[:, :-1], None, None)
        predicted_ids = output.argmax(dim=-1)[0]

    reverse_vocab = {i: w for w, i in vocab.items()}
    response = [reverse_vocab.get(idx.item(), UNK) for idx in predicted_ids]
    return " ".join(response)

user_input = "how are you"
reply = generate_reply(user_input, vocab, model, seq_len, device)
print("Bot:", reply)

torch.save(model.state_dict(), "chatbot_transformer.pt")
model.load_state_dict(torch.load("chatbot_transformer.pt"))