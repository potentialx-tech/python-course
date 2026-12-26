from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

data = load_iris()
X = data.data
y = data.target
print(X.shape)
print(X[0], data.target_names[y[0]])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=2
)
print(len(X_train), "to train and", len(X_test), "to test")

model = DecisionTreeClassifier(random_state=0)
model.fit(X_train, y_train)

on_train = accuracy_score(y_train, model.predict(X_train))
print(f"Accuracy on what it already saw: {on_train:.1%}")
on_test = accuracy_score(y_test, model.predict(X_test))
print(f"Accuracy on new flowers: {on_test:.1%}")

# A flower the model has never seen
new = [[6.0, 2.9, 4.5, 1.5]]
prediction = model.predict(new)
print("The new flower is:", data.target_names[prediction[0]])
