# Student Performance Prediction (SPP)

 This project aims to predict the final grade`G3` student can get by taking his/her studytime, previous markings, class attendance and related informations.

 ## Dataset
 This dataset came from the Machine Learning Repository hosted by UCI(University of California,Irvine).
 I didn't used Gits or Respo of fellow developers as the official dataset is untouched, citable source.

 files:
 - student-mat.csv
 - student-por.csv
 - student.txt
 - student-merge.R
 This project currently uses student-mat.csv only.

 ## Status
Created a separate virtual environment .venv with `py -m venv .venv`. It is done so that each project gets its own private set of packages, so one project's need can't break another's and also to avoid version conflicts as different projects can use different versions of the same packages.


First version complete. 

- Explored the UCI Student Performance data (`student-mat.csv`, 395 students, no missing values).
- Built a baseline (guess the average grade): test MAE 3.65.
- Trained a linear regression with all features: test MAE 1.65. Without the earlier grades `G1` and `G2`, it rises to 3.40, so those grades carry most of the predictive value.
- Trained a compact model on six inputs (`G1`, `G2`, `studytime`, `absences`, `failures`, `health`): test MAE 1.34.
- Built a small Streamlit app (`app.py`) that loads the saved compact model (`ui_model.joblib`) and predicts the final grade from those six inputs.

Next: cross-validation, a second model type, and investigating the students with a final grade of 0.

 ## Packages installed:
  1. Pandas(3.1.1): Loads and handles tabular data as Dataframes.
     Used for exploring and cleaning the student dataset.
  2. Scikit-learn(1.9.1): The machine learning library.
     Used later for models train/test splits and metrics.

 ## Results
     Baseline guess: 10.325949367088608
     Baseline MAE: 3.64585002403461
     Model MAE: 1.6466656197147518
     MAE without G1 and G2: 3.39526092580192
| Student row | Actual | Predicted (all features) | Predicted (no G1/G2) |
|---|---|---|---|
| 78 | 10 | 6.0 | 1.9 |
| 371 | 12 | 11.5 | 7.5 |
| 248 | 5 | 2.9 | 8.3 |
| 55 | 10 | 8.8 | 11.6 |
| 390 | 9 | 8.6 | 10.2 |
| 223 | 13 | 11.9 | 9.4 ||

| Model | Test MAE (79 students) |
|---|---|
| Baseline (guess 10.33 for everyone) | 3.65 |
| Linear regression, all features | 1.65 |
| Linear regression, without G1 and G2 | 3.40 |

## How to run the app

Requires Python 3 on Windows. The saved model was built with the versions pinned in `requirements.txt`.

1. Get the code:
```
git clone https://github.com/rohit-poudel/SPP.git
cd SPP
```

2. Create a virtual environment:
```
py -m venv .venv
```

3. Install the packages:
```
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

4. Start the app (run this from inside the SPP folder):
```
.\.venv\Scripts\python.exe -m streamlit run app.py
```

The app uses the saved model `ui_model.joblib` and asks for G1 and G2 (earlier grades), so you do not need the dataset to run it.