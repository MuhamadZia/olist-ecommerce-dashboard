import pandas as pd
import numpy as np
import random
from deep_translator import GoogleTranslator


def translate_text(text):
    try:
        result = GoogleTranslator(source='auto', target='en').translate(text)
        if result is None:
            return text
        return result
    except Exception:
        return text


def get_review_samples(word_series: pd.Series):
    n_comments = word_series.notnull().sum()

    n_samples = n_comments / (1 + n_comments * 0.05 ** 2)
    n_samples = np.round(n_samples)

    order_reviews_samples = random.sample(
        word_series.tolist(),
        np.int32(n_samples)
    )

    return order_reviews_samples


def translate_samples(word_series: pd.Series):
    samples = get_review_samples(word_series)
    return list(map(translate_text, samples))
