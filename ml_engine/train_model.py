import pandas as pd

from sklearn.feature_extraction.text import (
    CountVectorizer
)

from sklearn.naive_bayes import (
    MultinomialNB
)

import pickle


data = pd.read_csv(
    'training_data.csv'
)

vectorizer = CountVectorizer()

x = vectorizer.fit_transform(
    data['Description']
)

y = data['Category']

model = MultinomialNB()

model.fit(
    x,
    y
)

pickle.dump(
    (
        model,
        vectorizer
    ),
    open(
        'ml_engine/model.pkl',
        'wb'
    )
)

print(
    "Model trained"
)