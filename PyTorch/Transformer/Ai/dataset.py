import torch
from torch.utils.data import Dataset

def causal_mask(size):
    """Generates a causal (look-ahead) mask for decoder self-attention."""
    mask = torch.triu(torch.ones(1, size, size), diagonal=1).type(torch.int)
    return (mask == 0)

class BilingualDataset(Dataset):
    def __init__(self, ds, tokenizer_src, tokenizer_tgt, src_lang, tgt_lang, seq_len):
        super().__init__()
        self.ds = ds
        self.tokenizer_src = tokenizer_src
        self.tokenizer_tgt = tokenizer_tgt
        self.src_lang = src_lang
        self.tgt_lang = tgt_lang
        self.seq_len = seq_len

        self.sos_token = torch.tensor([tokenizer_src.token_to_id("[SOS]")], dtype=torch.int64)
        self.eos_token = torch.tensor([tokenizer_src.token_to_id("[EOS]")], dtype=torch.int64)
        self.pad_token = torch.tensor([tokenizer_src.token_to_id("[PAD]")], dtype=torch.int64)

    def __len__(self):
        return len(self.ds)

    def __getitem__(self, index):
        item = self.ds[index]
        src_text = item['translation'][self.src_lang]
        tgt_text = item['translation'][self.tgt_lang]

        src_ids = self.tokenizer_src.encode(src_text).ids
        tgt_ids = self.tokenizer_tgt.encode(tgt_text).ids

        src_pad_len = self.seq_len - len(src_ids) - 2
        tgt_pad_len = self.seq_len - len(tgt_ids) - 1

        if src_pad_len < 0 or tgt_pad_len < 0:
            raise ValueError("Sequence too long for specified seq_len")

        encoder_input = torch.cat([
            self.sos_token,
            torch.tensor(src_ids, dtype=torch.int64),
            self.eos_token,
            torch.tensor([self.pad_token] * src_pad_len, dtype=torch.int64)
        ])

        decoder_input = torch.cat([
            self.sos_token,
            torch.tensor(tgt_ids, dtype=torch.int64),
            torch.tensor([self.pad_token] * tgt_pad_len, dtype=torch.int64)
        ])

        label = torch.cat([
            torch.tensor(tgt_ids, dtype=torch.int64),
            self.eos_token,
            torch.tensor([self.pad_token] * tgt_pad_len, dtype=torch.int64)
        ])

        assert encoder_input.size(0) == self.seq_len
        assert decoder_input.size(0) == self.seq_len
        assert label.size(0) == self.seq_len

        encoder_mask = (encoder_input != self.pad_token).unsqueeze(0).unsqueeze(0).int()
        decoder_mask = (decoder_input != self.pad_token).unsqueeze(0).int() & causal_mask(self.seq_len)

        return {
            'encoder_input': encoder_input,
            'decoder_input': decoder_input,
            'encoder_mask': encoder_mask,
            'decoder_mask': decoder_mask,
            'label': label,
            'src_text': src_text,
            'tgt_text': tgt_text
        }