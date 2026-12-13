import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Генерация данных
np.random.seed(42)
n_samples = 1000

data = {
    "age": np.random.randint(18, 65, n_samples),
    "income": np.random.randint(20000, 200000, n_samples),
    "loan_amount": np.random.randint(50000, 1000000, n_samples),
    "loan_term": np.random.randint(6, 60, n_samples),
    "credit_history": np.random.randint(0, 2, n_samples),
    "dependents": np.random.randint(0, 4, n_samples),
    "monthly_payment": np.random.randint(0, 50000, n_samples) 
}

df = pd.DataFrame(data)

# Логика риска
def calculate_risk(row):
    monthly_income = row["income"] / 12
    dti = row["monthly_payment"] / monthly_income

    if row["credit_history"] == 0:
        return 0
    if dti > 0.45:
        return 0
    if row["loan_amount"] > (row["income"] * 12 * 4):
        return 0
    return 1

df["will_return"] = df.apply(calculate_risk, axis=1)

# Обучение
X = df.drop("will_return", axis=1)
y = df["will_return"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Обучение модели...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Точность модели: {accuracy * 100:.2f}%")

joblib.dump(model, "model.joblib")
print("Модель сохранена в файл model.joblib")