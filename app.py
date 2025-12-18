from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics.pairwise import cosine_similarity
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

# Variables globales pour les modèles
model_rf = None
model_gb = None
scaler = None
kmeans = None
pca = None
df_original = None
df_processed = None
feature_columns = None
label_encoders = {}

def load_and_prepare_data():
    """Charge et prépare les données"""
    global df_original, df_processed, feature_columns, label_encoders
    
    # Charger les données
    df = pd.read_csv('AmesHousing.csv')
    df_original = df.copy()
    
    # Sélectionner les colonnes importantes
    important_features = [
        'Gr Liv Area', 'Overall Qual', 'Year Built', 'Year Remod/Add',
        'Total Bsmt SF', 'Garage Area', 'Full Bath', 'Half Bath',
        'Bedroom AbvGr', 'TotRms AbvGrd', 'Fireplaces', 'Lot Area',
        'MS SubClass', 'Overall Cond', 'Neighborhood', 'House Style',
        'Exterior 1st', 'Foundation', 'Heating', 'Central Air',
        'Garage Type', 'Sale Condition', 'SalePrice'
    ]
    
    # Filtrer les colonnes existantes
    available_features = [col for col in important_features if col in df.columns]
    df = df[available_features].copy()
    
    # Gérer les valeurs manquantes
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col].fillna('None', inplace=True)
        else:
            df[col].fillna(df[col].median(), inplace=True)
    
    # Encoder les variables catégorielles
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
        label_encoders[col] = le
    
    df_processed = df
    feature_columns = [col for col in df.columns if col != 'SalePrice']
    
    return df

def train_models():
    """Entraîne tous les modèles"""
    global model_rf, model_gb, scaler, kmeans, pca
    
    print("🔄 Chargement et préparation des données...")
    df = load_and_prepare_data()
    
    # Préparer X et y
    X = df[feature_columns]
    y = df['SalePrice']
    
    # Normalisation
    print("🔄 Normalisation des données...")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Entraîner Random Forest
    print("🔄 Entraînement du modèle Random Forest...")
    model_rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model_rf.fit(X_scaled, y)
    
    # Entraîner Gradient Boosting
    print("🔄 Entraînement du modèle Gradient Boosting...")
    model_gb = GradientBoostingRegressor(n_estimators=100, random_state=42)
    model_gb.fit(X_scaled, y)
    
    # Clustering
    print("🔄 Entraînement du modèle de clustering...")
    kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
    df_processed['Cluster'] = kmeans.fit_predict(X_scaled)
    
    # PCA pour visualisation
    print("🔄 Réduction dimensionnelle (PCA)...")
    pca = PCA(n_components=2)
    pca_coords = pca.fit_transform(X_scaled)
    df_processed['PCA1'] = pca_coords[:, 0]
    df_processed['PCA2'] = pca_coords[:, 1]
    
    # Sauvegarder les modèles
    print("💾 Sauvegarde des modèles...")
    joblib.dump(model_rf, 'models/model_rf.pkl')
    joblib.dump(model_gb, 'models/model_gb.pkl')
    joblib.dump(scaler, 'models/scaler.pkl')
    joblib.dump(kmeans, 'models/kmeans.pkl')
    joblib.dump(pca, 'models/pca.pkl')
    joblib.dump(feature_columns, 'models/feature_columns.pkl')
    joblib.dump(label_encoders, 'models/label_encoders.pkl')
    
    print("✅ Tous les modèles ont été entraînés et sauvegardés!")

def load_models():
    """Charge les modèles sauvegardés"""
    global model_rf, model_gb, scaler, kmeans, pca, feature_columns, label_encoders, df_processed, df_original
    
    try:
        model_rf = joblib.load('models/model_rf.pkl')
        model_gb = joblib.load('models/model_gb.pkl')
        scaler = joblib.load('models/scaler.pkl')
        kmeans = joblib.load('models/kmeans.pkl')
        pca = joblib.load('models/pca.pkl')
        feature_columns = joblib.load('models/feature_columns.pkl')
        label_encoders = joblib.load('models/label_encoders.pkl')
        
        # Recharger les données
        load_and_prepare_data()
        
        print("✅ Modèles chargés avec succès!")
        return True
    except:
        print("⚠️ Modèles non trouvés. Entraînement en cours...")
        return False

@app.route('/')
def home():
    """Page d'accueil"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Prédiction du prix"""
    try:
        data = request.json
        
        # Créer un DataFrame avec les features
        input_data = pd.DataFrame([data])
        
        # S'assurer que toutes les colonnes sont présentes
        for col in feature_columns:
            if col not in input_data.columns:
                input_data[col] = 0
        
        # Réorganiser les colonnes
        input_data = input_data[feature_columns]
        
        # Normaliser
        input_scaled = scaler.transform(input_data)
        
        # Prédictions
        pred_rf = model_rf.predict(input_scaled)[0]
        pred_gb = model_gb.predict(input_scaled)[0]
        pred_avg = (pred_rf + pred_gb) / 2
        
        # Feature importance
        feature_importance = dict(zip(feature_columns, model_rf.feature_importances_))
        top_features = dict(sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)[:5])
        
        return jsonify({
            'success': True,
            'predictions': {
                'random_forest': float(pred_rf),
                'gradient_boosting': float(pred_gb),
                'average': float(pred_avg)
            },
            'top_features': top_features
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/recommend', methods=['POST'])
def recommend():
    """Système de recommandation"""
    try:
        data = request.json
        budget = data.get('budget', 200000)
        num_recommendations = data.get('num_recommendations', 5)
        
        # Filtrer par budget (±20%)
        budget_min = budget * 0.8
        budget_max = budget * 1.2
        
        filtered_df = df_processed[
            (df_processed['SalePrice'] >= budget_min) & 
            (df_processed['SalePrice'] <= budget_max)
        ].copy()
        
        if len(filtered_df) == 0:
            return jsonify({'success': False, 'error': 'Aucune propriété trouvée dans cette gamme de prix'})
        
        # Calculer la similarité
        X_filtered = filtered_df[feature_columns]
        X_scaled = scaler.transform(X_filtered)
        
        # Prendre un point de référence (budget moyen)
        reference_idx = (filtered_df['SalePrice'] - budget).abs().idxmin()
        reference_vector = X_scaled[filtered_df.index.get_loc(reference_idx)].reshape(1, -1)
        
        # Calculer similarité cosine
        similarities = cosine_similarity(reference_vector, X_scaled)[0]
        
        # Top N recommandations
        top_indices = similarities.argsort()[-num_recommendations:][::-1]
        recommendations = []
        
        for idx in top_indices:
            row_idx = filtered_df.index[idx]
            row = df_original.loc[row_idx]
            recommendations.append({
                'price': float(filtered_df.loc[row_idx, 'SalePrice']),
                'living_area': float(row.get('Gr Liv Area', 0)),
                'bedrooms': int(row.get('Bedroom AbvGr', 0)),
                'bathrooms': int(row.get('Full Bath', 0)),
                'year_built': int(row.get('Year Built', 0)),
                'overall_quality': int(row.get('Overall Qual', 0)),
                'similarity_score': float(similarities[idx])
            })
        
        return jsonify({
            'success': True,
            'recommendations': recommendations
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/clustering', methods=['GET'])
def clustering():
    """Analyse de clustering"""
    try:
        # Statistiques par cluster
        cluster_stats = []
        for cluster_id in range(5):
            cluster_data = df_processed[df_processed['Cluster'] == cluster_id]
            
            stats = {
                'cluster_id': int(cluster_id),
                'count': int(len(cluster_data)),
                'avg_price': float(cluster_data['SalePrice'].mean()),
                'min_price': float(cluster_data['SalePrice'].min()),
                'max_price': float(cluster_data['SalePrice'].max()),
                'pca_points': cluster_data[['PCA1', 'PCA2']].values.tolist()[:100]  # Limiter à 100 points
            }
            cluster_stats.append(stats)
        
        return jsonify({
            'success': True,
            'clusters': cluster_stats
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/stats', methods=['GET'])
def stats():
    """Statistiques générales"""
    try:
        return jsonify({
            'success': True,
            'total_properties': int(len(df_processed)),
            'avg_price': float(df_processed['SalePrice'].mean()),
            'median_price': float(df_processed['SalePrice'].median()),
            'min_price': float(df_processed['SalePrice'].min()),
            'max_price': float(df_processed['SalePrice'].max())
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    # Créer le dossier models s'il n'existe pas
    os.makedirs('models', exist_ok=True)
    
    # Charger ou entraîner les modèles
    if not load_models():
        train_models()
    
    # Lancer l'application
    app.run(debug=True, host='0.0.0.0', port=5000)
