# 📊 Projet Smart Grid – Guide de Lancement Rapide

Ce document explique comment **installer, configurer et exécuter** le projet *Smart Grid*, comprenant :

* un **notebook d’analyse des données**
* un **dashboard interactif avec Streamlit**

---

## 🛠️ 1. Prérequis

Avant de commencer, assurez-vous d’avoir installé :

* **Python 3.8 ou supérieur**
* **pip** (gestionnaire de paquets Python)

---

## 📦 2. Installation des dépendances

Ouvrez un terminal dans le dossier du projet et exécutez la commande suivante :

```bash
pip install pandas numpy scikit-learn matplotlib seaborn jupyter streamlit
```

---

## 🔧 3. Configuration des chemins (si nécessaire)

Les chemins sont actuellement configurés pour un environnement **Windows**.
Si vous utilisez **Linux / macOS** ou si vous avez déplacé le projet, modifiez les chemins des fichiers comme suit :

### 📘 Dans le fichier `Smart_Grid_Analysis.ipynb`

Recherchez les chemins du type :

```python
r"C:\Users\mabro\OneDrive\Desktop\Smart Grid Systems\dataset\dataset\..."
```

et remplacez-les par le chemin correspondant sur votre machine.

---

### 📊 Dans le fichier `dashboard.py`

Modifiez la ligne suivante si nécessaire :

```python
df = pd.read_csv(r"C:\Users\mabro\OneDrive\Desktop\Smart Grid Systems\dataset\dataset\dashboard_data.csv")
```

---

## ▶️ 4. Lancement du projet

### A. Lancer le Notebook d’analyse

Dans le terminal, exécutez :

```bash
jupyter notebook Smart_Grid_Analysis.ipynb
```

Cela ouvrira le notebook permettant d’exécuter toute l’analyse et les modèles.

---

### B. Lancer le Dashboard Streamlit

Toujours depuis le même dossier, lancez :

```bash
streamlit run dashboard.py
```

Le dashboard sera accessible automatiquement à l’adresse suivante :

 **[http://localhost:8501](http://localhost:8501)**

