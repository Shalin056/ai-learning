# Phase 1: LLM basics

**Status:** 🟡 In progress

## What you'll learn
- What an LLM actually does: predicting the next **token**, again and again
- **Tokenizers**: how text becomes numbers (you'll build a small one yourself)
- Talking to a local model from Python with Ollama
- **System prompts**, **temperature** and other settings that change the answers
- **Chat memory**: why the model forgets, and how to make it remember
- **Streaming**: showing the answer word by word, like ChatGPT

## What the chatbot can do at the end
A chat app with a simple web page (Gradio) that remembers the conversation and has its own personality.

## Tools
Ollama · `ollama` Python library · Hugging Face `tokenizers` · Gradio

## Lessons

| # | Lesson | File | Status |
|---|---|---|---|
| 1.1 | [Tokenizers: how an LLM reads text](#lesson-11-tokenizers) | [`01_tokenizers.py`](01_tokenizers.py) | ✅ Done (2026-12-26) |
| 1.1b | [Comparing real tokenizers](#lesson-11b-comparing-real-tokenizers) | [`02_compare_tokenizers.py`](02_compare_tokenizers.py) | ✅ Done (2026-12-27) |

---

# Lesson 1.1: Tokenizers

**File:** [`01_tokenizers.py`](01_tokenizers.py)
**Goal:** train a small tokenizer on my own study notes and see how it cuts up text.

## The idea

An LLM can't read letters. It only works with **numbers**. A **tokenizer** is the translator:

```
"LLMs can read tokens!"  →  ['LLMs', ' can', ' read', ' tokens', '!']  →  a list of ID numbers
        text                              tokens                             what the model sees
```

This lesson uses a method called **BPE (Byte-Pair Encoding)**:

1. Start with single characters.
2. Find the pair of pieces that sit next to each other **most often**, and glue them into one new token.
3. Repeat until the vocabulary is as big as you asked for.

So text that appears often ends up as **one token**, and rare text stays in **many small pieces**.

## How to run it

Run it from the **project folder**, because the script looks for `data/corpus` starting from the folder the terminal is in:

```powershell
python lessons/01_llm_basics/01_tokenizers.py
```

> `data/corpus/` holds my private notes, so it isn't on GitHub. To run this yourself, put a few `.txt` files of your own in that folder.

## The code

```python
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
```

## Line by line

**Lines 1–2: bring in tools**
- `from X import Y` means "from library X, load only Y".
- `Path` helps us work with files and folders. It's built into Python.
- `tokenizers` is Hugging Face's library. We take five parts from it: the tokenizer itself, and the pieces it's built from.

**Lines 4–5: read my notes**
```python
files = sorted(Path("data/corpus").glob("*.txt"))
texts = [f.read_text(encoding = "utf-8") for f in files]
```
- `.glob("*.txt")` finds every file whose name ends in `.txt`. The `*` means "any name".
- `sorted(...)` puts them in alphabetical order.
- The second line is a **list comprehension**, a short way to write a loop: "for each file `f` in `files`, read its text, and collect the results in a list".
- `encoding="utf-8"` tells Python how the letters are stored in the file, so special characters are read correctly.

**Lines 7–8: check that we read something**
- `len(files)` counts the files.
- `sum(len(t) for t in texts)` adds up the length of every text.
- This check is worth having: with a wrong path, Python gives **no error**, just `Files read: 0`.

**Lines 10–12: build an empty tokenizer**
```python
tokenizer = Tokenizer(models.BPE())
tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
tokenizer.decoder = decoders.ByteLevel()
```
- `models.BPE()` says "use the BPE method". It knows nothing yet.
- The **pre-tokenizer** does a first rough cut into words, before BPE starts. `ByteLevel` works on **bytes**, the 256 basic building blocks of all computer text, so it can handle any language or emoji. It also marks each space with the symbol `Ġ`.
- `add_prefix_space=False` means "don't add an extra space at the start of my text".
- The **decoder** does the reverse: it joins the pieces and turns `Ġ` back into a space.

**Lines 14–20: train it**
```python
trainer = trainers.BpeTrainer(
    vocab_size=2000,
    min_frequency=2,
    initial_alphabet=pre_tokenizers.ByteLevel.alphabet()
)
tokenizer.train_from_iterator(texts, trainer)
```
- `vocab_size=2000`: stop when there are 2,000 different tokens.
- `min_frequency=2`: only glue a pair together if it appears at least twice.
- `initial_alphabet=...`: start with all 256 bytes, so no text is ever impossible to encode.
- `train_from_iterator(texts, trainer)` does the learning. This is where the progress bars come from.

**Lines 22–28: use it**
- `tokenizer.encode(sentence)` turns text into tokens. The result holds both the pieces (`.tokens`) and their numbers (`.ids`).
- `tokenizer.decode(encoding.ids)` turns the numbers back into text. We get the same sentence back, so nothing was lost.

**Lines 30–33: compare words**
- `for word in [...]` repeats the indented lines once per word.
- `" " + word` puts a space in front, because that's how a word normally appears in a sentence. `model` and ` model` (with a space) are **different tokens**.
- `f"..."` is an **f-string**: anything inside `{ }` is replaced by its value. `{word:>13}` means "make it 13 characters wide, pushed to the right", which lines the words up.

## My output (`vocab_size=2000`)

```
Files read:  7
Characters of text:  184277
[00:00:00] Compute merges      ██████████ 1744     /     1744
Vocabulary size:  2000

Sentence:  Hello, I am Shalin Bhavsar.
Tokens:  ['H', 'el', 'lo', ',', 'ĠI', 'Ġa', 'm', 'ĠS', 'h', 'al', 'in', 'ĠB', 'ha', 'v', 's', 'ar', '.']
IDs:  [39, 546, 423, 11, 466, 258, 76, 344, 71, 272, 257, 503, 680, 85, 82, 286, 13]
Decoded:  Hello, I am Shalin Bhavsar.

 Common Words vs rare words:
        model -> 1 tokens: ['Ġmodel']
        pizza -> 4 tokens: ['Ġp', 'iz', 'z', 'a']
```
*(Progress bars shortened.)*

**Where does 1744 come from?** The tokenizer starts with 256 bytes, and each merge adds one token: `256 + 1744 = 2000`. The same sum works for my other runs: `256 + 244 = 500` and `256 + 4744 = 5000`.

## My experiments

### Experiment 1: what does vocabulary size change?

Number of tokens each word needs. "Times in my notes" counts the exact word.

| Word | Times in my notes | Vocab 500 | Vocab 2000 | Vocab 5000 |
|---|---|---|---|---|
| model | 273 | 1 | 1 | 1 |
| retrieval | 28 | 4 | 1 | 1 |
| embedding | 11 | 6 | 1 | 1 |
| tokenizer | 9 | 4 | 2 | 1 |
| true | 5 | 3 | 2 | 1 |
| honest | 1 | 3 | 3 | 1 |
| wise | 0 | 3 | 2 | 2 |
| power | 0 | 3 | 3 | 2 |
| evil | 0 | 3 | 3 | 2 |
| hippopotamus | 0 | 8 | 7 | 7 |

- **The more often a word appears, the sooner it gets its own token.** `model` has one even in the smallest vocabulary.
- **A bigger vocabulary means fewer pieces**, but only for text like the training text. `hippopotamus` is still 7 pieces at 5,000, because my notes never mention it.
- **`honest` appears only once, so why is it 1 token at 5,000?** My notes also contain `honestly` and `honesty`. BPE counts *pieces*, not whole words, so all three helped to build `Ġhonest`.
- **No word ever fails.** An unknown word is simply split into smaller pieces.

### Experiment 2: my own name

| Vocab size | Tokens in `Hello, I am Shalin Bhavsar.` |
|---|---|
| 500 | 20 |
| 2000 | 17 |
| 5000 | 15 |

My name is split into many pieces at every size, because it isn't in the notes. Real LLMs do the same with uncommon names.

### Experiment 3: guess first, then run

**My guess:** `pizza` will need more tokens than `model`.
**Result (vocab 2000):** `model` = 1 token, `pizza` = 4 tokens. ✅ Correct!

**Why:** my notes say "model" 273 times but mention pizza only once. Once isn't enough: the most frequent pairs get glued together first, and `min_frequency=2` skips any pair seen only one time. Think of tokens as LEGO bricks: the tokenizer made one big brick for `model`, but has to build `pizza` from small ones.

### So why not always use a huge vocabulary?

It's a trade-off. A bigger vocabulary gives shorter token lists, which means less work per sentence. But the model must learn something about every token, and very rare tokens don't appear often enough to learn well. Real LLMs usually have somewhere between about 30,000 and 260,000 tokens. Llama 3.2, the model on my laptop, has about 128,000.

## Errors I hit (and what they taught me)

| What I saw | Cause | Fix | Lesson |
|---|---|---|---|
| `ImportError: cannot import name 'trainers' from 'tokenizers'` | pip installed version 1.0.1, which can use tokenizers but no longer train them | Put `tokenizers<1` in `requirements.txt` | **Pin versions.** Libraries change, and an update can break working code |
| (spotted before running) `.glob(".txt")` | Missing `*` | `.glob("*.txt")` | Not every mistake gives an error. This one would have quietly found 0 files |
| (spotted before running) running from inside `lessons\01_llm_basics` | `data/corpus` is a **relative path** | Run from the project folder | Relative paths start from the terminal's folder, not the script's folder |

## What I learned

- LLMs see **token IDs**, not letters. That's a big reason they can struggle with spelling and counting letters.
- BPE builds tokens by gluing together the most frequent pairs.
- `Ġ` just means "there's a space here".
- A tokenizer reflects the text it was trained on: common words are short, unknown words are long.
- Tokens are the unit for model limits and API prices, so the same idea can "cost" more when it's written in unusual words.

---

# Lesson 1.1b: Comparing real tokenizers

**File:** [`02_compare_tokenizers.py`](02_compare_tokenizers.py)
**Goal:** give the same sentence to two real tokenizers and see how differently they cut it.

## Why are they different?

The people who build a tokenizer make four choices:

| Choice | In LEGO words |
|---|---|
| **Training text** | Which words did it see a lot? |
| **Vocabulary size** | How many bricks fit in the box? |
| **Cutting rules** | What gets changed or cut first? (e.g. make everything lowercase) |
| **Method** | How are bricks chosen? GPT-2 uses **BPE**, BERT uses **WordPiece** |

## The code

```python
from tokenizers import Tokenizer

sentence = "I love pizza and tokenization!"

for name in ["openai-community/gpt2", "google-bert/bert-base-uncased"]:
    tokenizer = Tokenizer.from_pretrained(name)
    encoding = tokenizer.encode(sentence)
    print("\nModel: ", name)
    print("Vocabulary size: ", tokenizer.get_vocab_size())
    print("Tokens: ", encoding.tokens)
    print("IDs: ", encoding.ids)
```

- The names are addresses on the **Hugging Face Hub**, a website where people share models: `owner/model-name`.
- The `for` loop runs the same lines once for each model.
- `Tokenizer.from_pretrained(name)` downloads a tokenizer that is **already trained**. It gets only the tokenizer file (about 1 MB), not the whole model. The file is then kept on the PC, so the next run doesn't download it again.
- There's no training here, so there are no training progress bars.

## My output

```
Model:  openai-community/gpt2
Vocabulary size:  50257
Tokens:  ['I', 'Ġlove', 'Ġpizza', 'Ġand', 'Ġtoken', 'ization', '!']
IDs:  [40, 1842, 14256, 290, 11241, 1634, 0]

Model:  google-bert/bert-base-uncased
Vocabulary size:  30522
Tokens:  ['[CLS]', 'i', 'love', 'pizza', 'and', 'token', '##ization', '!', '[SEP]']
IDs:  [101, 1045, 2293, 10733, 1998, 19204, 3989, 999, 102]
```

## What it shows

| | My tokenizer (vocab 2000) | GPT-2 | BERT (uncased) |
|---|---|---|---|
| Trained on | My 7 AI notes | Millions of web pages | Books and Wikipedia |
| Vocabulary | 2,000 | 50,257 | 30,522 |
| `pizza` | **4 tokens** | **1 token** (ID 14256) | **1 token** (ID 10733) |
| Capital `I` | Kept | Kept | Changed to `i` |
| How it shows spaces | `Ġ` = a space comes before | `Ġ` = a space comes before | `##` = this piece continues the word before it |
| Extra tokens | None | None | `[CLS]` at the start, `[SEP]` at the end |

- **`pizza` is one brick here.** Both were trained on huge amounts of everyday text, where pizza is a common word.
- **The same word has a different ID in each model.** That's why you can't mix one model's tokenizer with another model.
- **Both cut `tokenization` into `token` + `ization`.** Reusing common endings saves space in the vocabulary.

## The warning I saw

`Warning: You are sending unauthenticated requests to the HF Hub` is **not an error**. It means I downloaded without logging in, which is fine for small public files. A free account token (`HF_TOKEN`) only gives faster downloads and higher limits. If I ever make one, it goes in `.env`, never in the code.

## What I learned

- Different model families usually have their own tokenizer, so the same sentence can have a different number of tokens in each.
- `from_pretrained` means "download something already trained". I'll use it a lot in later phases.
