import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('omw-1.4')
nltk.download('stopwords')


import nltk
import nltk
import string
import pandas as pd

from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords


def process_text(text):

    tokens = word_tokenize(text.lower())

    stop_words = set(stopwords.words("english"))

    filtered_tokens = []

    for word in tokens:
        if word not in stop_words and word not in string.punctuation:
            filtered_tokens.append(word)

    stemmer = PorterStemmer()
    lemmatizer = WordNetLemmatizer()

    words = []
    stems = []
    lemmas = []

    for word in filtered_tokens:

        stem = stemmer.stem(word)
        lemma = lemmatizer.lemmatize(word)

        words.append(word)
        stems.append(stem)
        lemmas.append(lemma)

    df = pd.DataFrame({
        "Word": words,
        "Stem": stems,
        "Lemma": lemmas
    })

    return df