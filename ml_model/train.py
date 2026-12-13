import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

np.random.seed(42)
n_samples = 5000

# Генерация данных (реалистичные диапазоны)
data = {
    "age": np.random.randint(18, 65, n_samples),
    "income": np.random.randint(20000, 200000, n_samples),
    "loan_amount": np.random.randint(50000, 2000000, n_samples),
    "loan_term": np.random.randint(6, 120, n_samples),
    "credit_history": np.random.randint(0, 2, n_samples),
    "dependents": np.random.randint(0, 4, n_samples),
    "monthly_payment": np.random.randint(0, 50000, n_samples) 
}

df = pd.DataFrame(data)

# Банковская логика отсева (бинарная)
def calculate_risk(row):
    monthly_income = row["income"] / 12
    
    # Ежемесячный платеж по новому кредиту (аннуитет, 20% годовых)
    monthly_rate = 0.20 / 12
    n = row["loan_term"]
    S = row["loan_amount"]
    new_payment = S * (monthly_rate * (1 + monthly_rate)**n) / ((1 + monthly_rate)**n - 1)
    
    total_payment = new_payment + row["monthly_payment"]
    dti = total_payment / monthly_income

    # 1. Плохая кредитная история -> отказ
    if row["credit_history"] == 0:
        return 0
    
    # 2. DTI > 50% -> отказ (слишком большая нагрузка)
    if dti > 0.50:
        return 0
    
    # 3. Сумма кредита > 5 годовых доходов -> отказ
    if row["loan_amount"] > (row["income"] * 12 * 5):
        return 0
    
    # 4. Возраст < 21 -> отказ
    if row["age"] < 21:
        return 0

    # 5. Если DTI > 40% и есть иждивенцы -> отказ
    if dti > 0.40 and row["dependents"] > 2:
        return 0

    # Во всех остальных случаях -> одобрено
    return 1

df["will_return"] = df.apply(calculate_risk, axis=1)

# Обучение классификатора
X = df.drop("will_return", axis=1)
y = df["will_return"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Обучение модели...")
# Увеличиваем количество деревьев для стабильности
model = RandomForestClassifier(n_estimators=200, max_depth=12, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Точность модели: {accuracy * 100:.2f}%")

joblib.dump(model, "model.joblib")
print("Модель сохранена в файл model.joblib")