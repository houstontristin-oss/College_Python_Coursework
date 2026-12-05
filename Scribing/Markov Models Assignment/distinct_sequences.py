"""
Count distinct n-word sequences in a tidied corpus and plot the results.
"""
import string
from matplotlib import pyplot as plt

CORPUS = 'alice.txt'
MAX_N = 20
PLOT_FILE = 'distinct_sequences_plot.png'


def get_tidied_corpus(file_path):
    punctuation = string.punctuation.replace('-', '')
    translator = str.maketrans('', '', punctuation)

    cleaned_lines = []
    try:
        with open(file_path, 'r') as fh:
            for line in fh:
                if not line.startswith('#'):
                    line = line.strip()
                    line = line.translate(translator)
                    words = line.lower().split()
                    cleaned_lines.append(' '.join(words))
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return ""

    return ' '.join(cleaned_lines)



def count_distinct_sequences(words, max_n):
    counts = []
    for n in range(1, max_n + 1):
        sequences = set()
        for i in range(len(words) - n + 1):
            sequences.add(tuple(words[i:i + n]))
        counts.append(len(sequences))
    return counts


if __name__ == '__main__':
    corpus = get_tidied_corpus(CORPUS)
    words = corpus.split()

    ns = list(range(1, MAX_N + 1))
    counts = count_distinct_sequences(words, MAX_N)

    for n, count in zip(ns, counts):
        print(f'n={n}: {count}')

    plt.plot(ns, counts)
    plt.xlabel('n')
    plt.ylabel('number of distinct n-tuples')
    plt.savefig(PLOT_FILE)
    plt.show()
