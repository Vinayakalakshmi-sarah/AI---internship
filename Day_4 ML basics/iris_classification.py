
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target
print("IRIS FLOWER CLASSIFICATION")
print("Dataset:")
print(df.head())
print("Features:")
print(iris.feature_names)
print("Flower Labels:")
print(iris.target_names)
X = iris.data
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("\nTraining Data:", len(X_train))
print("Testing Data:", len(X_test))
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
print("Model Training Completed")
y_pred = model.predict(X_test)
print("Actual Values:")
print(y_test)
print("Predicted Values:")
print(y_pred)
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy * 100, "%")
print("PREDICTED FLOWER NAMES:")
for i in range(len(y_pred)):
    print(iris.target_names[y_pred[i]])
