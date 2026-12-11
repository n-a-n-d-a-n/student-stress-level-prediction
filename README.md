# 🎓 Student Stress Level Prediction

A Machine Learning-based web application that predicts the stress level of students based on various academic, lifestyle, and personal factors.

🔗 **Live Demo:** [machine-learning-ten-kappa.vercel.app](https://machine-learning-ten-kappa.vercel.app)

---

## 📸 Preview

![App Screenshot](assets/screenshot.jpeg)



---

## 🚀 Project Overview

This classroom project uses five questionnaire ratings to estimate the stress label recorded in the bundled dataset. It has limited predictive performance and has not been clinically validated.

---

## 🧠 Features

- 📊 Predicts student stress level across 5 levels (Very Low → Very High)
- 📁 Trained on the included questionnaire dataset
- ⚙️ StandardScaler preprocessing + ML classifier
- 🌐 Web-based interface built with Flask
- 📈 Simple input form for instant predictions
- 📦 Modular, clean project structure

---

## 🏗️ Project Structure

```
student-stress-level-prediction/
│
├── dataset/           # Dataset used for training
├── model/             # Saved ML models (.pkl files)
├── templates/         # HTML templates (UI)
├── training/          # Model training scripts / notebooks
├── assets/            # Screenshots and images for README
│
├── app.py             # Main Flask application
├── requirements.txt   # Python dependencies
├── .gitignore         # Files excluded from version control
└── README.md          # Project documentation
```

---

## ⚙️ Tech Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Language    | Python 3.x                          |
| ML Library  | Scikit-learn                        |
| Data        | Pandas, NumPy                       |
| Backend     | Flask                               |
| Frontend    | HTML, CSS                           |
| Deployment  | Vercel                              |

---

## 📊 Machine Learning Workflow

The repository contains 520 labeled rows with 99 distinct combinations of the five
input ratings. Identical input combinations stay in the same partition.
The scaler learns its mean and variance from the training partition only.

## Model performance

With scikit-learn 1.8.0 and split seed 42, logistic regression trained on 415 rows
(79 response patterns). On 105 held-out rows (20 patterns), it correctly classified
25 labels, giving **23.81% accuracy** and **0.2210 macro F1**. These are results
from one split of this dataset. They do not establish individual health risk.

To reproduce the evaluation from the repository root:

```sh
python training/train_model.py --output-dir rebuilt-model
```

Omit `--output-dir` to update the artifacts loaded by Flask. For exploratory plots,
install matplotlib and seaborn and add `--plots`.

## 📌 Input Parameters

| Feature                   | Description                        | Range |
|---------------------------|------------------------------------|-------|
| Sleep Quality             | Quality of sleep                   | 1–5   |
| Headache Frequency        | How often headaches occur          | 1–5   |
| Academic Performance      | Self-rated academic performance    | 1–5   |
| Study Load                | Amount of study pressure           | 1–5   |
| Extracurricular Activity  | Involvement in activities          | 1–5   |

---

## 📈 Output

The model predicts one of five stress levels:

| Label         | Emoji |
|---------------|-------|
| Very Low      | 😌    |
| Low           | 🙂    |
| Moderate      | 😐    |
| High          | 😟    |
| Very High     | 😫    |

---

## 🖥️ How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/n-a-n-d-a-n/student-stress-level-prediction.git
cd student-stress-level-prediction
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python app.py
```

### 4. Open in Browser

```
http://127.0.0.1:5000/
```

---

## 🌍 Deployment

Live on Vercel: [machine-learning-ten-kappa.vercel.app](https://machine-learning-ten-kappa.vercel.app)

---

## 💡 Future Enhancements

- [ ] Add Deep Learning models (LSTM, ANN)
- [ ] Improve UI/UX design with React frontend
- [ ] Real-time stress tracking dashboard
- [ ] Personalized stress-reduction recommendations
- [ ] Integration with wearable device APIs

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 👨‍💻 Author

**Nandan (n-a-n-d-a-n)**  
AI & Data Science Student - VIT Pune  
🚀 Open Source Enthusiast
