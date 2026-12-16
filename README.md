<div align="center">

# 📚 My Personal Learning Notes (2024–25)

**My journey from Python basics to Deep Learning and Agentic AI, kept with every mistake and retry.**

![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20AI-1C3C3C)

</div>

---

## 👋 About

I started learning programming and data science in **June 2024**. This repository has the notes, practice notebooks and projects I made along the way, roughly in the order I learned them.

They're **real learning notes**, not a polished course. You'll find:

- notebooks I repeated many times (`Copy`, `(1)`, `Practice 22-06-2025` …)
- my own comments explaining things to myself, sometimes wrongly at first
- small experiments that turned into projects

I'm sharing them so others can see how I learned, what I understood, what I got wrong, and how I fixed it.

> **📅 Why GitHub shows December 2026:** I uploaded everything at once in **December 2026**, so every commit shows that date. The work itself was done **June 2024 – January 2026**. See [Proof of dates](#-proof-of-dates) below for screenshots of the original file dates from my laptop.

---

## 📑 Contents

- [Learning timeline](#-learning-timeline)
- [Repository structure](#-repository-structure)
- [Projects](#-projects)
- [Tech stack](#-tech-stack)
- [Proof of dates](#-proof-of-dates)
- [What is not included](#-what-is-not-included)
- [How to use](#%EF%B8%8F-how-to-use)
- [Author](#-author)

---

## 🗓 Learning timeline

These dates come from the files' own "Date modified" timestamps.

| When | Folder | What I learned |
|---|---|---|
| Jun – Aug 2024 | `First Programing Journey` | My first steps: Python basics, NumPy, Pandas, Seaborn, Scikit-learn, **R**, **SQL** |
| Nov 2024 → | `TensorFlow` | Neural networks, gradient descent, loss functions, handwritten digits, precision/recall, GPU benchmarking |
| Nov 2024 → | `Pandas` | Series, DataFrames, groupby, merge/concat, stack/unstack, interpolation, time-series analysis |
| Feb 2025 | `Seaborn` | Statistical plots |
| Feb – Jun 2025 | `matplotlib` | Line, bar, box, scatter, pie, stem, step, area plots, subplots, saving figures |
| Feb – Jun 2025 | `Numpy` | Arrays, data types, broadcasting, slicing, reshape, copy vs view, search/sort, matrices |
| Feb – Nov 2025 | `Python practice` | Strings, lists/tuples, dict/set, loops, functions & recursion, OOP, file I/O, modules |
| Mar 2025 → | `PyTorch` | Workflow, classification, computer vision, custom datasets, RNN, NLP, Transformers, speech recognition |
| Apr 2025 | `MongoDb` | CRUD, operators, cursor methods, aggregation, indexing, schema validation, transactions, PyMongo |
| May 2025 → | `Machine learning` | Regression, classification, clustering, PCA, SVM, trees, ensembles, outliers, GridSearchCV + projects |
| May – Jun 2025 | `Model deployment` | Deploying the Bangalore house price model with a server |
| Jun 2025 | `PythonProject` | Small Python project |
| Jun 2025 | `Agentic Ai` | **LangGraph**: graphs, conditional edges, chatbot, tools, memory, LangSmith, human-in-the-loop |
| Jun – Jul 2025 | `Reinforcement learning` | Q-learning, SARSA, Q-network and SARSA-network on CartPole |
| Jul 2025 → Jan 2026 | `Project` | Bigger projects: chatbots, image classification, skin disease classifier, sales forecasting |

---

## 📂 Repository structure

```
.
├── First Programing Journey/   # 2024: Python, NumPy, Pandas, Seaborn, Scikit-learn, R, SQL
├── Python practice/            # Core Python practice
├── Numpy/
├── Pandas/
├── matplotlib/
├── Seaborn/
├── MongoDb/                    # MongoDB shell scripts + PyMongo
├── Machine learning/           # Algorithms + Basic & Advance projects
├── Model deployment/           # Bangalore house price (model + server)
├── TensorFlow/                 # Deep learning with TensorFlow/Keras
├── PyTorch/                    # Deep learning with PyTorch (CV, NLP, RNN, Transformers)
├── Reinforcement learning/     # Q-learning, SARSA, CartPole
├── Agentic Ai/                 # LangGraph agents
├── Project/                    # Chatbots, image classification, skin disease, sales forecasting
├── PythonProject/
└── proof/                      # Screenshots proving the original dates
```

---

## 🚀 Projects

### Machine learning (`Machine learning/Project`)

| Project | What it does |
|---|---|
| 🎬 **Movie Recommendation System** | Recommends similar movies from TMDB data, built end to end as an app. A second version uses OMDb |
| 🏠 **House Price Prediction** | Bangalore and Mumbai house prices with regression, plus deployment (`Model deployment/`) |
| 📉 **Customer Churn Prediction** | Predicts which telecom customers will leave |
| 📈 **Stock Prediction** | Keras model + small app |
| 🌦 **Weather Forecasting** | Forecasting from a weather dataset |
| 🧑 **Image Detection** | Classifies sports celebrities' faces with classic ML + a server |
| 🐦 **Twitter Sentiment Analysis** | Positive/negative tweet classification with ML |

### Deep learning & AI (`Project/`, `PyTorch/`, `TensorFlow/`, `Agentic Ai/`)

| Project | What it does |
|---|---|
| 💬 **Chatbots** | Intent-based chatbot, LSTM next-word predictor, question-answer RNN |
| 🩺 **Skin Disease Classifier** | CNN and ResNet models on skin cancer images. Full project: [Automated_skin_disease_classifier](https://github.com/BabluKumarJha/Automated_skin_disease_classifier) |
| 🏔 **Image Classification** | Intel scene images (buildings, glacier, mountain …) and chest X-rays |
| 📊 **Sales Forecasting** | SARIMA, Prophet, linear regression, RNN/LSTM/GRU on the Kaggle store-item demand dataset |
| 🗣 **Speech Recognition** | DeepSpeech-style speech-to-text in PyTorch on LibriSpeech |
| 📝 **NLP** | Text preprocessing, text representation, POS tagging, text classification, Quora duplicate questions |
| 🤖 **Agentic AI** | LangGraph chatbot with tools, memory, LangSmith tracing and human-in-the-loop |
| 🎮 **Reinforcement Learning** | Q-learning and SARSA agents, then neural-network versions on CartPole |

---

## 🛠 Tech stack

| Area | Tools |
|---|---|
| Languages | Python, R, SQL, JavaScript (MongoDB shell) |
| Data analysis | NumPy, Pandas, Matplotlib, Seaborn |
| Machine learning | Scikit-learn, XGBoost, Prophet, statsmodels |
| Deep learning | TensorFlow / Keras, PyTorch, torchvision |
| NLP & AI agents | NLTK, LangChain, LangGraph, LangSmith |
| Databases | MongoDB, SQL Server |
| Tools | Jupyter, VS Code, PyCharm, RStudio, Git |

---

## 🕰 Proof of dates

All screenshots were taken on my laptop on **16 Dec 2026**. The **Windows clock** at the bottom of each one shows the day it was taken. The **"Date modified"** column shows when the work was done. I cropped out my sidebar for privacy.

<details>
<summary><b>Click to see all screenshots</b></summary>

#### Main folder
![python folder](proof/00-python-root-folder.png)

#### First Programing Journey
All folders here show 24-04-2025, the day I moved them into one place. The files inside are from Jun – Aug 2024.

![First Programing Journey](proof/01-first-programing-journey.png)

#### Agentic AI
![Agentic AI](proof/02-agentic-ai.png)

#### Machine learning
![Machine learning](proof/03-machine-learning.png)

#### matplotlib
![matplotlib](proof/04-matplotlib.png)

#### MongoDB
![MongoDB](proof/05-mongodb.png)

#### NumPy
![NumPy](proof/06-numpy.png)

#### Pandas
![Pandas](proof/07-pandas.png)

#### TensorFlow
The 3 sub-folders at the top show 16-12-2026 because I moved them that day. The notebooks date from Nov 2024 onwards.

![TensorFlow](proof/08-tensorflow.png)

#### Reinforcement learning
![Reinforcement learning](proof/09-reinforcement-learning.png)

#### PyTorch
![PyTorch](proof/10-pytorch.png)

</details>

A few files show **December 2026** dates because I edited them just before uploading to remove API keys.

---

## 🚫 What is not included

Some things you can see in the screenshots are **left out on purpose**:

| Left out | Why |
|---|---|
| Virtual environments (`myenv`, `myvenv`, `.venv`) | Just installed libraries. Recreate them with `pip install` |
| `.env` files, API keys, passwords | Secrets never go on GitHub |
| MongoDB program and database files | Only my MongoDB notes and scripts are included |
| Large datasets and model files | Over GitHub's 100 MB limit or many GB in total (LibriSpeech, FashionMNIST, skin-cancer images, Intel scene images, `similarity.pkl` …). Most are public, so download them from Kaggle or the official sites |
| Notebooks with company or personal documents | Some practice notebooks used real work files and personal documents, so I kept them private |
| Editor and cache folders | `.ipynb_checkpoints`, `__pycache__` |

---

## ▶️ How to use

```bash
git clone https://github.com/BabluKumarJha/my_personal_learning_notes-2024_25.git
cd my_personal_learning_notes-2024_25
pip install numpy pandas matplotlib seaborn scikit-learn jupyter
jupyter notebook
```

- Open any folder and run the notebooks.
- Some notebooks need a dataset that isn't included (see above). Download it and put it next to the notebook, or change the file path.
- Many notebooks use Windows paths like `C:\Users\...`. Change them to your own path.
- The deep learning folders also need `tensorflow` or `torch`.

> ⚠️ These are **learning notes**. Some explanations may be wrong or incomplete. That's part of the journey 🙂

---

## 👤 Author

**Bablu Kumar Jha**
Data Science • Machine Learning • Deep Learning • Agentic AI

[![GitHub](https://img.shields.io/badge/GitHub-BabluKumarJha-181717?logo=github)](https://github.com/BabluKumarJha)

If these notes helped you, a ⭐ would mean a lot!
