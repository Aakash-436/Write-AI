"""Week 1 Foundation Task 2: Tokenizer Comparison (BPE vs WordPiece vs SentencePiece).

Trains BPE, WordPiece, and SentencePiece tokenizers on the exact same sample corpus
and compares how each tokenizes unseen/compound sentences (plus tiktoken cl100k_base BPE).
"""

from dataclasses import dataclass
from pathlib import Path
import tempfile

import sentencepiece as spm
import tiktoken
from tokenizers import Tokenizer
from tokenizers.models import BPE, WordPiece
from tokenizers.pre_tokenizers import Whitespace
from tokenizers.trainers import BpeTrainer, WordPieceTrainer

SAMPLE_CORPUS: tuple[str, ...] = (
    "Large language models process text by breaking sentences into subword tokens.",
    "Tokenization splits unfamiliar or compound words into smaller reusable pieces.",
    "Byte Pair Encoding merges the most frequent character pairs iteratively.",
    "WordPiece scores subword merges by likelihood and marks continuations with ##.",
    "SentencePiece treats spaces as explicit symbols so tokenization is reversible.",
    "Prompt engineering, temperature sampling, and embeddings shape LLM outputs.",
    "WriteAI uses Python, Streamlit, and the Google Gemini API for writing tasks.",
)

DEFAULT_TEST_TEXT = "Tokenization handles unbelievable subword combinations cleanly!"


@dataclass(frozen=True)
class TokenizerResult:
    """Comparison metrics for a single tokenizer run."""

    name: str
    token_count: int
    tokens: list[str]


def _train_bpe_tokenizer(corpus: tuple[str, ...], vocab_size: int = 110) -> Tokenizer:
    tokenizer = Tokenizer(BPE(unk_token="[UNK]"))
    tokenizer.pre_tokenizer = Whitespace()
    trainer = BpeTrainer(vocab_size=vocab_size, special_tokens=["[UNK]"])
    tokenizer.train_from_iterator(corpus, trainer=trainer)
    return tokenizer


def _train_wordpiece_tokenizer(corpus: tuple[str, ...], vocab_size: int = 110) -> Tokenizer:
    tokenizer = Tokenizer(WordPiece(unk_token="[UNK]"))
    tokenizer.pre_tokenizer = Whitespace()
    trainer = WordPieceTrainer(vocab_size=vocab_size, special_tokens=["[UNK]"])
    tokenizer.train_from_iterator(corpus, trainer=trainer)
    return tokenizer


def _tokenize_sentencepiece(corpus: tuple[str, ...], text: str, vocab_size: int = 110) -> list[str]:
    """Train a tiny SentencePiece unigram model in a temporary folder and encode `text`."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        corpus_file = tmp_path / "corpus.txt"
        model_prefix = tmp_path / "spm_model"
        corpus_file.write_text("\n".join(corpus), encoding="utf-8")

        spm.SentencePieceTrainer.train(
            input=str(corpus_file),
            model_prefix=str(model_prefix),
            vocab_size=vocab_size,
            model_type="unigram",
            character_coverage=1.0,
            minloglevel=2,
        )
        processor = spm.SentencePieceProcessor(model_file=f"{model_prefix}.model")
        return list(processor.encode(text, out_type=str))


def compare_tokenizers(text: str, corpus: tuple[str, ...] = SAMPLE_CORPUS) -> list[TokenizerResult]:
    """Compare BPE, WordPiece, SentencePiece, and tiktoken BPE on the same input text."""
    bpe_tok = _train_bpe_tokenizer(corpus)
    wp_tok = _train_wordpiece_tokenizer(corpus)

    bpe_tokens = bpe_tok.encode(text).tokens
    wp_tokens = wp_tok.encode(text).tokens
    sp_tokens = _tokenize_sentencepiece(corpus, text)

    enc = tiktoken.get_encoding("cl100k_base")
    tiktoken_tokens = [enc.decode_single_token_bytes(tid).decode("utf-8", errors="replace") for tid in enc.encode(text)]

    return [
        TokenizerResult(name="BPE (trained on corpus)", token_count=len(bpe_tokens), tokens=bpe_tokens),
        TokenizerResult(name="WordPiece (trained on corpus)", token_count=len(wp_tokens), tokens=wp_tokens),
        TokenizerResult(name="SentencePiece (trained on corpus)", token_count=len(sp_tokens), tokens=sp_tokens),
        TokenizerResult(name="tiktoken BPE (cl100k_base)", token_count=len(tiktoken_tokens), tokens=tiktoken_tokens),
    ]


def main() -> None:
    """Print a side-by-side comparison table for the sample test text."""
    print(f"Input text: {DEFAULT_TEST_TEXT!r}\n")
    for res in compare_tokenizers(DEFAULT_TEST_TEXT):
        print(f"--- {res.name} ({res.token_count} tokens) ---")
        print(res.tokens)
        print()


if __name__ == "__main__":
    main()
