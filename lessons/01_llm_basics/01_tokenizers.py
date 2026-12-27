from pathlib import Path
from tokenizers import Tokenizer, models, pre_tokenizers, trainers, decoders

files = sorted(Path("data/corpus").glob("*.txt"))
texts = [f.read_text(encoding = "utf-8") for f in files]

print("Files read: ", len(files))
print("Characters of text: ",sum(len(t) for t in texts) )

tokenizer = Tokenizer(models.BPE())
tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
tokenizer.decoder = decoders.ByteLevel()

trainer = trainers.BpeTrainer(
    vocab_size=2000,
    min_frequency=2,
    initial_alphabet=pre_tokenizers.ByteLevel.alphabet()  
)
tokenizer.train_from_iterator(texts, trainer)
print("Vocabulary size: ", tokenizer.get_vocab_size())

sentence = "Hello, I am Shalin Bhavsar."
encoding = tokenizer.encode(sentence)

print("\nSentence: ", sentence)
print("Tokens: ", encoding.tokens)
print("IDs: ", encoding.ids)
print("Decoded: ", tokenizer.decode(encoding.ids))

print("\n Common Words vs rare words:")
for word in ["model", "pizza"]:
    pieces = tokenizer.encode(" " + word).tokens
    print(f"{word:>13} -> {len(pieces)} tokens: {pieces}") 

