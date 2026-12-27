from tokenizers import Tokenizer

sentence = "I love pizza and tokenization!"

for name in ["openai-community/gpt2", "google-bert/bert-base-uncased"]:
    tokenizer = Tokenizer.from_pretrained(name)
    encoding = tokenizer.encode(sentence)
    print("\nModel: ", name)
    print("Vocabulary size: ", tokenizer.get_vocab_size())
    print("Tokens: ", encoding.tokens)
    print("IDs: ", encoding.ids)