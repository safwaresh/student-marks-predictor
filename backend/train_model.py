import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

# 1. Load past student data from the CSV file
df = pd.read_csv("students.csv")

# 2. Separate input features (X) and target output (y)
X = df[["hours_studied", "attendance", "previous_score", "sleep_hours"]]
y = df["final_marks"]

# 3. Split data: 80% for training, 20% for testing unseen records
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Create and train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Evaluate accuracy on the test set
preds = model.predict(X_test)
print(f"MAE: {mean_absolute_error(y_test, preds):.2f}")
print(f"R² Score: {r2_score(y_test, preds):.2f}")

# 6. Save the trained model so Flask can reuse it without retraining
joblib.dump(model, "model.pkl")
print("Model saved to model.pkl")