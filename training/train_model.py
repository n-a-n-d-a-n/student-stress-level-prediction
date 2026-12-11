"""Rebuild the classifier and evaluate it on held-out questionnaire responses."""
import argparse
import pickle
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]


def train(output_dir, plots=False):
    data = pd.read_csv(ROOT / "dataset" / "Student Stress Factors.csv")
    features = data.drop(columns="stress_level")
    target = data["stress_level"]
    groups = features.groupby(list(features.columns)).ngroup()
    split = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_idx, test_idx = next(split.split(features, target, groups))
    scaler = StandardScaler().fit(features.iloc[train_idx])
    model = LogisticRegression(max_iter=1000)
    model.fit(scaler.transform(features.iloc[train_idx]), target.iloc[train_idx])
    predictions = model.predict(scaler.transform(features.iloc[test_idx]))
    y_test = target.iloc[test_idx]
    print(f"Training: {len(train_idx)} rows, {groups.iloc[train_idx].nunique()} response patterns")
    print(f"Test: {len(test_idx)} rows, {groups.iloc[test_idx].nunique()} response patterns")
    print(f"Accuracy: {accuracy_score(y_test, predictions):.4f}")
    print(f"Macro F1: {f1_score(y_test, predictions, labels=model.classes_, average='macro', zero_division=0):.4f}")
    print(classification_report(y_test, predictions, labels=model.classes_, zero_division=0))
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, obj in [("stress_model.pkl", model), ("scaler.pkl", scaler)]:
        with (output_dir / name).open("wb") as stream:
            pickle.dump(obj, stream)
    if plots:
        import matplotlib.pyplot as plt
        import seaborn as sns

        sns.countplot(x="stress_level", data=data)
        data.hist(figsize=(10, 8))
        plt.figure()
        sns.heatmap(data.corr(), annot=True, cmap="coolwarm")
        plt.figure()
        sns.boxplot(x="stress_level", y="study_load", data=data)
        plt.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "model")
    parser.add_argument("--plots", action="store_true", help="Show exploratory charts (requires seaborn and matplotlib)")
    args = parser.parse_args()
    train(args.output_dir, args.plots)
