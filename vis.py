import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud


def word_frequency_plot(words):

    freq = Counter(words)

    top_words = dict(freq.most_common(20))

    plt.figure(figsize=(10,5))
    plt.bar(top_words.keys(), top_words.values())
    plt.xticks(rotation=60)
    plt.title("Top 20 Word Frequencies")
    plt.tight_layout()

    return plt


def wordcloud_plot(words):

    text = " ".join(words)

    wc = WordCloud(width=800, height=400, background_color="white").generate(text)

    plt.figure(figsize=(10,5))
    plt.imshow(wc)
    plt.axis("off")

    return plt