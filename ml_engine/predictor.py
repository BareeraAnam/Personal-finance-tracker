import pickle
from .utils import clean_text

model,vectorizer = pickle.load(

    open(
        'ml_engine/model.pkl',
        'rb'
    )
)
def predict_category(text):

    text = clean_text(text)

    data = vectorizer.transform([text])

    prediction = model.predict(data)

    return prediction[0]