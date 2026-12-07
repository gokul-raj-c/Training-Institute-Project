
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


class TextPreprocessor:

    def __init__(self):

        # Load English stopwords
        self.stop_words = set(stopwords.words('english'))

        # Preserve negation words
        important_words = {'no', 'not', 'nor', 'never',
            'who', 'what', 'where', 'when',
            'why', 'how', 'which'}


        # Remove negation words from stopwords
        self.stop_words = self.stop_words - important_words

        # Initialize WordNet Lemmatizer
        self.lemmatizer = WordNetLemmatizer()

    def preprocess(self, text):

        # Convert to lowercase
        text = text.lower()

        # Remove URLs
        text = re.sub(r'https?://\S+|www\.\S+', '', text)

        # Remove special characters and numbers
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)

        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text).strip()

        # Tokenization
        tokens = word_tokenize(text)

        # Stopword removal
        tokens = [
            word for word in tokens
            if word not in self.stop_words
        ]

        # Lemmatization
        tokens = [
            self.lemmatizer.lemmatize(word)
            for word in tokens
        ]

        return tokens
