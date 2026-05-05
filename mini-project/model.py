import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

def train_model():
    df = pd.read_csv("data.csv")

    le_trend = LabelEncoder()
    le_decision = LabelEncoder()

    df['trend'] = le_trend.fit_transform(df['trend'])
    df['decision'] = le_decision.fit_transform(df['decision'])

    X = df[['price', 'volume', 'trend']]
    y = df['decision']

    model = DecisionTreeClassifier()
    model.fit(X, y)

    joblib.dump(model, "model.pkl")
    joblib.dump(le_trend, "trend_encoder.pkl")
    joblib.dump(le_decision, "decision_encoder.pkl")

if __name__ == "__main__":
    train_model()
