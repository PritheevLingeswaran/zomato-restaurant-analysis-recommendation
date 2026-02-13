import re

def get_stopwords():
    # Try NLTK stopwords. Fallback to sklearn.
    try:
        import nltk
        from nltk.corpus import stopwords
        from nltk.stem import WordNetLemmatizer

        nltk.download("stopwords", quiet=True)
        nltk.download("wordnet", quiet=True)
        nltk.download("omw-1.4", quiet=True)

        STOPWORDS = set(stopwords.words("english"))
        lemmatizer = WordNetLemmatizer()
        return STOPWORDS, lemmatizer
    except Exception:
        from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
        return set(ENGLISH_STOP_WORDS), None

def clean_text(text: str, stopwords_set, lemmatizer=None) -> str:
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    tokens = []
    for w in text.split():
        if w in stopwords_set or len(w) <= 2:
            continue
        if lemmatizer:
            w = lemmatizer.lemmatize(w)
        tokens.append(w)
    return " ".join(tokens)
