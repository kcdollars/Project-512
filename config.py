try:
    from transformers import T5Tokenizer
except Exception as exc:  # pragma: no cover - depends on local environment
    T5Tokenizer = None
    TOKENIZER_IMPORT_ERROR = str(exc)
    Tokenizer = None
else:
    TOKENIZER_IMPORT_ERROR = None
    try:
        Tokenizer = T5Tokenizer.from_pretrained('t5-large')
    except Exception as exc:  # pragma: no cover - depends on network availability
        Tokenizer = None
        TOKENIZER_IMPORT_ERROR = str(exc)


BATCH_SIZE = 1
EPOCHS = 5
LEARNING_RATE = 3e-5
MAX_INPUT_LEN = 50
MAX_TARGET_LEN = 36