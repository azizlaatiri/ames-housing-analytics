# 📦 Guide d'Installation - Ames Housing Analytics

## 🔴 Problème Détecté
Python n'est pas installé sur votre système Windows.

## ✅ Solution : Installer Python

### Étape 1 : Télécharger Python

1. **Allez sur le site officiel de Python** :
   - URL : https://www.python.org/downloads/
   
2. **Téléchargez Python 3.11 ou 3.12** (version recommandée)
   - Cliquez sur le bouton "Download Python 3.x.x"

### Étape 2 : Installer Python

1. **Lancez l'installateur** que vous venez de télécharger

2. **⚠️ IMPORTANT : Cochez "Add Python to PATH"** 
   - Cette option est en bas de la fenêtre d'installation
   - C'est ESSENTIEL pour que Python fonctionne dans le terminal

3. **Cliquez sur "Install Now"**

4. **Attendez la fin de l'installation** (quelques minutes)

5. **Cliquez sur "Close"** quand c'est terminé

### Étape 3 : Vérifier l'Installation

Ouvrez un **nouveau** terminal PowerShell et tapez :

```powershell
python --version
```

Vous devriez voir quelque chose comme : `Python 3.11.x` ou `Python 3.12.x`

### Étape 4 : Installer les Dépendances

Dans le terminal, naviguez vers le dossier du projet :

```powershell
cd C:\Users\azizl\CascadeProjects\ames-housing-app
```

Puis installez les packages nécessaires :

```powershell
pip install flask pandas numpy scikit-learn joblib
```

### Étape 5 : Lancer l'Application

```powershell
python app.py
```

### Étape 6 : Accéder à l'Application

Ouvrez votre navigateur et allez à :
```
http://localhost:5000
```

---

## 🌐 Alternative : Déploiement en Ligne (SANS Installation Python)

Si vous ne souhaitez pas installer Python localement, vous pouvez déployer l'application directement en ligne sur des plateformes gratuites :

### Option A : Streamlit Cloud (Recommandé - Plus Simple)

J'ai créé une version Streamlit de l'application qui peut être déployée gratuitement.

**Avantages** :
- ✅ Pas besoin d'installer Python localement
- ✅ Déploiement gratuit
- ✅ URL publique accessible partout
- ✅ Interface moderne et interactive

**Fichiers créés** :
- `app_streamlit.py` - Version Streamlit de l'application
- `requirements.txt` - Dépendances

**Étapes** :
1. Créez un compte sur https://streamlit.io/cloud
2. Connectez votre compte GitHub
3. Créez un nouveau repository avec les fichiers du projet
4. Déployez depuis Streamlit Cloud
5. Votre application sera accessible via une URL publique

### Option B : Render.com (Pour Flask)

**Avantages** :
- ✅ Déploiement gratuit
- ✅ Support Flask natif
- ✅ URL publique

**Étapes** :
1. Créez un compte sur https://render.com
2. Créez un nouveau "Web Service"
3. Connectez votre repository GitHub
4. Render détectera automatiquement Flask
5. Déployez !

### Option C : PythonAnywhere

**Avantages** :
- ✅ Compte gratuit disponible
- ✅ IDE en ligne inclus
- ✅ Pas besoin de Git

**Étapes** :
1. Créez un compte sur https://www.pythonanywhere.com
2. Uploadez vos fichiers via l'interface web
3. Configurez l'application Flask
4. Votre app sera accessible via une URL

---

## 📊 Résumé des Options

| Option | Difficulté | Coût | Temps | Recommandation |
|--------|-----------|------|-------|----------------|
| **Installation Locale** | Moyenne | Gratuit | 15 min | ⭐⭐⭐ Meilleur pour développement |
| **Streamlit Cloud** | Facile | Gratuit | 10 min | ⭐⭐⭐⭐⭐ **RECOMMANDÉ** |
| **Render.com** | Facile | Gratuit | 15 min | ⭐⭐⭐⭐ Bon pour Flask |
| **PythonAnywhere** | Moyenne | Gratuit | 20 min | ⭐⭐⭐ Alternative solide |

---

## 🆘 Besoin d'Aide ?

Si vous rencontrez des problèmes :

1. **Python ne s'installe pas** : Vérifiez que vous avez les droits administrateur
2. **"Add to PATH" oublié** : Désinstallez et réinstallez Python en cochant cette option
3. **pip ne fonctionne pas** : Utilisez `python -m pip` au lieu de `pip`
4. **Erreurs de packages** : Essayez `pip install --upgrade pip` d'abord

---

## 🎯 Prochaines Étapes

1. ✅ Installer Python (ou choisir le déploiement en ligne)
2. ✅ Installer les dépendances
3. ✅ Lancer l'application
4. ✅ Profiter de votre application de ML ! 🚀
