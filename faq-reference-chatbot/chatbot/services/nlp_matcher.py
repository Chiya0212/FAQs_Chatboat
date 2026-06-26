import re

import nltk
import numpy as np
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

_NLTK_RESOURCES = [
    ("tokenizers/punkt", "punkt"),
    ("tokenizers/punkt_tab", "punkt_tab"),
    ("corpora/stopwords", "stopwords"),
    ("corpora/wordnet", "wordnet"),
]


def _ensure_nltk_data():
    for path, package in _NLTK_RESOURCES:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(package, quiet=True)


class FAQMatcher:
    """Match user questions to FAQs using NLP preprocessing and cosine similarity."""

    SIMILARITY_THRESHOLD = 0.15

    def __init__(self):
        _ensure_nltk_data()
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))

    def preprocess(self, text: str) -> str:
        """Clean, tokenize, lemmatize, and remove stopwords from text."""
        if not text:
            return ""

        text = text.lower()
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        tokens = word_tokenize(text)
        tokens = [
            self.lemmatizer.lemmatize(token)
            for token in tokens
            if token not in self.stop_words and len(token) > 1
        ]
        return " ".join(tokens)

    def find_best_match(self, user_question: str, faqs: list) -> dict | None:
        """
        Return the FAQ with the highest cosine similarity to the user question.
        Each FAQ item must have: id, question, answer.
        """
        if not user_question or not faqs:
            return None

        processed_question = self.preprocess(user_question)
        if not processed_question:
            return None

        faq_questions = [self.preprocess(faq["question"]) for faq in faqs]
        corpus = faq_questions + [processed_question]

        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(corpus)

        user_vector = tfidf_matrix[-1]
        faq_vectors = tfidf_matrix[:-1]
        similarities = cosine_similarity(user_vector, faq_vectors).flatten()

        best_index = int(np.argmax(similarities))
        best_score = float(similarities[best_index])

        if best_score < self.SIMILARITY_THRESHOLD:
            return {
                "matched": False,
                "score": best_score,
                "answer": (
                    "Sorry, I couldn't find a matching answer. "
                    "Try rephrasing your question or browse the FAQ list."
                ),
                "faq_id": None,
                "matched_question": None,
            }

        best_faq = faqs[best_index]
        return {
            "matched": True,
            "score": best_score,
            "answer": best_faq["answer"],
            "faq_id": best_faq["id"],
            "matched_question": best_faq["question"],
        }
