# 🏠 Ames Housing Analytics - Application Web de Machine Learning

Application web interactive pour l'analyse immobilière basée sur le dataset Ames Housing.

## 🎯 Fonctionnalités

### 💰 Prédiction de Prix
- Estimation du prix d'une propriété basée sur ses caractéristiques
- Utilisation de deux modèles : Random Forest et Gradient Boosting
- Affichage de la moyenne des prédictions pour plus de précision

### 🔍 Système de Recommandation
- Recommandations personnalisées basées sur le budget
- Calcul de similarité entre propriétés
- Filtrage intelligent par gamme de prix (±20%)

### 📊 Segmentation du Marché
- Clustering K-Means avec 5 segments
- Analyse des caractéristiques de chaque segment
- Statistiques détaillées par cluster

### 📈 Statistiques Globales
- Vue d'ensemble du marché immobilier
- Prix moyen, médian, minimum et maximum
- Nombre total de propriétés

## 🚀 Installation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

2. **Copier le fichier de données**
Copiez le fichier `AmesHousing.csv` dans le répertoire principal de l'application.

3. **Lancer l'application**
```bash
python app.py
```

4. **Accéder à l'application**
Ouvrez votre navigateur et allez à : `http://localhost:5000`

## 📁 Structure du Projet

```
ames-housing-app/
│
├── app.py                  # Application Flask principale
├── requirements.txt        # Dépendances Python
├── AmesHousing.csv        # Dataset (à copier)
├── README.md              # Ce fichier
│
├── templates/
│   └── index.html         # Interface utilisateur
│
└── models/                # Modèles entraînés (créé automatiquement)
    ├── model_rf.pkl
    ├── model_gb.pkl
    ├── scaler.pkl
    ├── kmeans.pkl
    ├── pca.pkl
    ├── feature_columns.pkl
    └── label_encoders.pkl
```

## 🔧 Technologies Utilisées

### Backend
- **Flask** : Framework web Python
- **Pandas** : Manipulation de données
- **NumPy** : Calculs numériques
- **Scikit-learn** : Modèles de machine learning
  - Random Forest Regressor
  - Gradient Boosting Regressor
  - K-Means Clustering
  - PCA (Analyse en Composantes Principales)
- **Joblib** : Sauvegarde/chargement des modèles

### Frontend
- **HTML5** : Structure
- **CSS3** : Design moderne et responsive
- **JavaScript** : Interactivité et appels API

## 📊 Modèles de Machine Learning

### 1. Random Forest Regressor
- 100 arbres de décision
- Utilisé pour la prédiction de prix
- Fournit l'importance des features

### 2. Gradient Boosting Regressor
- 100 estimateurs
- Approche d'ensemble pour améliorer la précision
- Complète le Random Forest

### 3. K-Means Clustering
- 5 clusters pour la segmentation
- Identifie les différents segments du marché
- Basé sur les caractéristiques normalisées

### 4. PCA (Principal Component Analysis)
- Réduction à 2 dimensions
- Visualisation des clusters
- Conservation de l'information principale

## 🎨 Interface Utilisateur

L'interface est conçue avec une approche moderne et intuitive :
- **Design Gradient** : Couleurs violettes élégantes
- **Responsive** : S'adapte à tous les écrans
- **Animations** : Transitions fluides
- **Cards** : Organisation claire des informations
- **Tabs** : Navigation facile entre les fonctionnalités

## 🔄 Workflow de l'Application

1. **Premier lancement** : 
   - Chargement des données
   - Entraînement des modèles
   - Sauvegarde des modèles

2. **Lancements suivants** :
   - Chargement des modèles pré-entraînés
   - Démarrage instantané

3. **Utilisation** :
   - Sélection d'une fonctionnalité via les tabs
   - Saisie des paramètres
   - Obtention des résultats en temps réel

## 📝 Notes

- Les modèles sont entraînés automatiquement au premier lancement
- Le temps d'entraînement initial peut prendre quelques minutes
- Les modèles sont sauvegardés pour un chargement rapide ultérieur
- L'application utilise le port 5000 par défaut

## 🎓 Contexte Académique

Ce projet a été développé dans le cadre d'une analyse du dataset Ames Housing, qui contient des informations détaillées sur les ventes de maisons à Ames, Iowa.

### Objectifs Business (BO)
- **BO1** : Estimation rapide et fiable du prix immobilier
- **BO2** : Recommandations personnalisées pour les acheteurs
- **BO3** : Segmentation stratégique du marché

### Objectifs Data Science (DSO)
- **DSO1** : Modèles de régression performants
- **DSO2** : Système de recommandation basé sur la similarité
- **DSO3** : Clustering et analyse de segments

## 🚀 Améliorations Futures

- Ajout de graphiques interactifs (Plotly, Chart.js)
- Visualisation 3D des clusters
- Export des résultats en PDF
- Historique des prédictions
- Comparaison de plusieurs propriétés
- Authentification utilisateur
- Base de données pour sauvegarder les recherches

## 📧 Support

Pour toute question ou problème, veuillez créer une issue sur le repository.

---

**Développé avec ❤️ pour l'analyse immobilière intelligente**
