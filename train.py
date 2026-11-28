from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pandas as pd
import joblib

df = pd.read_csv(r"data\raw\student\student-mat.csv", sep=";")

y = df["G3"]
X = df.drop(columns=["G3"])

print("converting the text")
X_encoded = pd.get_dummies(X, drop_first=True)
print(X_encoded.shape)

X_train, X_test, y_train, y_test = train_test_split(X_encoded, y, test_size=0.2, random_state=42)
print("X_train", X_train.shape)
print("y_train", y_train.shape)
print("X_test", X_test.shape)
print("y_test", y_test.shape)

print("Features X:", X_encoded.shape)#feature
print("Target y:", y.shape)#target 

guess = y_train.mean()#x_train not used as it has features and y_train used as it has grades
errors = (y_test -guess).abs()#y_test has the true grade
mae = errors.mean() #got 3.65
print("Baseline guess:", guess)
print("Baseline MAE:", mae)

print("Number of diff types of datas except numeric:")
print(X.select_dtypes(exclude="number").nunique())

#model training

model = LinearRegression()
model.fit(X_train, y_train)
predicted = model.predict(X_test)
model_mae = (y_test - predicted).abs().mean()
print("Model MAE:", model_mae)

print("Experiment: without G1 and G2")
X_small = X_encoded.drop(columns=["G1", "G2"])
print("Small Table:", X_small.shape)
Xs_train, Xs_test, ys_train, ys_test = train_test_split(X_small,y,test_size=0.2, random_state=42)
small_model = LinearRegression()
small_model.fit (Xs_train,ys_train)
small_predicted = small_model.predict(Xs_test)
small_mae = (ys_test - small_predicted).abs().mean()
print("MAE without G1 and G2:", small_mae)

compare = pd.DataFrame({
    "actual": y_test,
    "predicted_all": predicted.round(1),
    "predicted_no_G1_G2": small_predicted.round(1),

})
print("First 10 test students: real vs predicted grades")
print(compare.head(10))


print("Compact model: 6 inputs")
X_ui = df[["G1", "G2", "studytime", "absences", "failures", "health"]]
Xu_train, Xu_test, yu_train, yu_test = train_test_split(X_ui, y, test_size=0.2, random_state=42)
ui_model = LinearRegression()
ui_model.fit(Xu_train, yu_train)
ui_predicted = ui_model.predict(Xu_test)
ui_mae = (yu_test - ui_predicted).abs().mean()
print("Compact model MAE:", ui_mae)

joblib.dump(ui_model, "ui_model.joblib")
print("Saved the compact model to ui_model.joblib")
loaded_model = joblib.load("ui_model.joblib")
print("Loaded model, first 3 predictions:", loaded_model.predict(Xu_test)[:3])
print("Original model, first 3 predicitions:", ui_predicted[:3])