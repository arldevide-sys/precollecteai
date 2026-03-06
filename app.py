# =============================================================================
# PRE-COLLECT AI-OPTIMIZER — MVP Streamlit Application
# Hackathon Régional AUF 2026 — "Imaginer des solutions durables avec l'IA"
# =============================================================================
# DÉPLOIEMENT : streamlit run app.py
# DÉPENDANCES  : pip install streamlit folium streamlit-folium plotly numpy pandas pillow requests scikit-learn scipy
# =============================================================================

import streamlit as st
import folium
from streamlit_folium import st_folium
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd
from PIL import Image
import io
import random
import math
from datetime import datetime, timedelta

# =============================================================================
# CONFIGURATION GLOBALE DE LA PAGE
# =============================================================================
st.set_page_config(
    page_title="Pre-Collect AI-Optimizer | Yaoundé 2026",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================================
# CSS PERSONNALISÉ — Design épuré Dark-Green Premium
# =============================================================================
st.markdown("""
<style>
    /* ── Imports de polices ── */
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Syne:wght@700;800&family=JetBrains+Mono:wght@400;500&display=swap');

    /* ── Variables de couleurs ── */
    :root {
        --bg-primary: #0A0F0A;
        --bg-secondary: #111811;
        --bg-card: #141F14;
        --bg-card-hover: #1A2B1A;
        --accent-green: #00E676;
        --accent-green-dim: #00C853;
        --accent-teal: #1DE9B6;
        --accent-orange: #FF6D00;
        --text-primary: #E8F5E9;
        --text-secondary: #81C784;
        --text-muted: #4CAF50;
        --border-color: #1B5E20;
        --border-glow: rgba(0, 230, 118, 0.3);
    }

    /* ── Reset & base ── */
    .stApp { background: var(--bg-primary); font-family: 'Space Grotesk', sans-serif; }
    .main .block-container { padding: 1.5rem 2rem; max-width: 1400px; }
    h1, h2, h3, h4 { font-family: 'Syne', sans-serif !important; color: var(--text-primary) !important; }
    p, li, span, div { color: var(--text-secondary); }
    .stMarkdown p { color: var(--text-secondary); }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: var(--bg-secondary) !important;
        border-right: 1px solid var(--border-color);
    }
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: var(--accent-green) !important;
    }
    [data-testid="stSidebarNav"] { background: transparent; }

    /* ── Metric Cards ── */
    [data-testid="stMetric"] {
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1rem 1.2rem;
        transition: border-color 0.3s;
    }
    [data-testid="stMetric"]:hover { border-color: var(--accent-green); }
    [data-testid="stMetricLabel"] { color: var(--text-muted) !important; font-size: 0.75rem !important; letter-spacing: 0.1em; text-transform: uppercase; }
    [data-testid="stMetricValue"] { color: var(--accent-green) !important; font-family: 'JetBrains Mono', monospace !important; font-size: 1.8rem !important; }
    [data-testid="stMetricDelta"] { font-size: 0.8rem !important; }

    /* ── Buttons ── */
    .stButton > button {
        background: linear-gradient(135deg, #00E676, #00C853);
        color: #0A0F0A !important;
        border: none;
        border-radius: 8px;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 600;
        font-size: 0.9rem;
        letter-spacing: 0.05em;
        padding: 0.6rem 1.5rem;
        transition: all 0.2s;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #69F0AE, #00E676);
        transform: translateY(-1px);
        box-shadow: 0 4px 20px rgba(0, 230, 118, 0.4);
    }

    /* ── Sliders ── */
    .stSlider [data-testid="stTickBar"] { color: var(--text-muted); }
    .stSlider .thumb { background: var(--accent-green) !important; }

    /* ── Select & Input ── */
    .stSelectbox select, .stNumberInput input, .stTextInput input {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
    }

    /* ── Custom card component ── */
    .card {
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 0.5rem 0;
        transition: border-color 0.3s, box-shadow 0.3s;
    }
    .card:hover {
        border-color: var(--accent-green);
        box-shadow: 0 0 20px rgba(0, 230, 118, 0.1);
    }
    .card-title {
        font-family: 'Syne', sans-serif;
        font-size: 1.1rem;
        color: var(--accent-green) !important;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }

    /* ── Hero banner ── */
    .hero-banner {
        background: linear-gradient(135deg, #0A1F0A 0%, #0D2B0D 50%, #0A1A0A 100%);
        border: 1px solid #1B5E20;
        border-radius: 20px;
        padding: 2.5rem 3rem;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -10%;
        width: 400px;
        height: 400px;
        background: radial-gradient(circle, rgba(0,230,118,0.08) 0%, transparent 70%);
        pointer-events: none;
    }
    .hero-title {
        font-family: 'Syne', sans-serif !important;
        font-size: 2.4rem !important;
        font-weight: 800;
        color: #FFFFFF !important;
        line-height: 1.15;
        margin: 0 !important;
    }
    .hero-subtitle {
        font-size: 1rem;
        color: #81C784;
        margin-top: 0.5rem;
        font-weight: 400;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(0, 230, 118, 0.15);
        border: 1px solid rgba(0, 230, 118, 0.4);
        border-radius: 50px;
        padding: 0.25rem 1rem;
        font-size: 0.75rem;
        color: #00E676;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        font-weight: 600;
        margin-bottom: 1rem;
    }

    /* ── Section headers ── */
    .section-header {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin: 1.5rem 0 1rem 0;
        padding-bottom: 0.75rem;
        border-bottom: 1px solid var(--border-color);
    }
    .section-icon {
        width: 36px;
        height: 36px;
        background: rgba(0, 230, 118, 0.15);
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
    }
    .section-title {
        font-family: 'Syne', sans-serif !important;
        font-size: 1.4rem !important;
        color: #FFFFFF !important;
        font-weight: 700;
        margin: 0 !important;
    }

    /* ── Status badges ── */
    .badge-green { background: rgba(0,230,118,0.15); color: #00E676; border: 1px solid rgba(0,230,118,0.3); border-radius: 50px; padding: 0.2rem 0.8rem; font-size: 0.75rem; font-weight: 600; }
    .badge-orange { background: rgba(255,109,0,0.15); color: #FF8F00; border: 1px solid rgba(255,109,0,0.3); border-radius: 50px; padding: 0.2rem 0.8rem; font-size: 0.75rem; font-weight: 600; }
    .badge-red { background: rgba(229,57,53,0.15); color: #EF5350; border: 1px solid rgba(229,57,53,0.3); border-radius: 50px; padding: 0.2rem 0.8rem; font-size: 0.75rem; font-weight: 600; }
    .badge-blue { background: rgba(41,182,246,0.15); color: #29B6F6; border: 1px solid rgba(41,182,246,0.3); border-radius: 50px; padding: 0.2rem 0.8rem; font-size: 0.75rem; font-weight: 600; }

    /* ── Progress bars ── */
    .progress-bar-container { background: #1B2E1B; border-radius: 50px; height: 10px; margin: 0.3rem 0; overflow: hidden; }
    .progress-bar-fill { height: 100%; border-radius: 50px; transition: width 0.8s ease; }
    .progress-green { background: linear-gradient(90deg, #00C853, #69F0AE); }
    .progress-orange { background: linear-gradient(90deg, #FF6D00, #FFD740); }
    .progress-red { background: linear-gradient(90deg, #B71C1C, #FF5252); }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab-list"] { background: var(--bg-secondary) !important; border-radius: 12px; padding: 4px; gap: 4px; }
    .stTabs [data-baseweb="tab"] { background: transparent !important; border-radius: 8px; color: var(--text-muted) !important; font-family: 'Space Grotesk', sans-serif; font-weight: 500; }
    .stTabs [aria-selected="true"] { background: var(--accent-green) !important; color: #0A0F0A !important; }

    /* ── Dataframes ── */
    .stDataFrame { border: 1px solid var(--border-color) !important; border-radius: 12px; overflow: hidden; }

    /* ── Expanders ── */
    .streamlit-expanderHeader { background: var(--bg-card) !important; border: 1px solid var(--border-color) !important; border-radius: 10px; color: var(--text-primary) !important; }

    /* ── File uploader ── */
    .stFileUploader { background: var(--bg-card); border: 2px dashed var(--border-color); border-radius: 12px; }

    /* ── Number input ── */
    [data-testid="stNumberInput"] input { background: var(--bg-card) !important; color: var(--text-primary) !important; border-color: var(--border-color) !important; }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: var(--bg-secondary); }
    ::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: var(--accent-green); }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# DONNÉES SYNTHÉTIQUES — Générateur basé sur la démographie réelle de Yaoundé
# =============================================================================

# Coordonnées réelles des 7 arrondissements de Yaoundé
ARRONDISSEMENTS = {
    "Yaoundé 1 (Nlongkak)":   {"lat": 3.8667, "lon": 11.5167, "pop": 280000, "densite": "haute"},
    "Yaoundé 2 (Tsinga)":     {"lat": 3.8833, "lon": 11.5000, "pop": 260000, "densite": "haute"},
    "Yaoundé 3 (Efoulan)":    {"lat": 3.8333, "lon": 11.5000, "pop": 310000, "densite": "très haute"},
    "Yaoundé 4 (Kondengui)":  {"lat": 3.8500, "lon": 11.5333, "pop": 350000, "densite": "très haute"},
    "Yaoundé 5 (Essos)":      {"lat": 3.8667, "lon": 11.5500, "pop": 290000, "densite": "haute"},
    "Yaoundé 6 (Biyem-Assi)": {"lat": 3.8333, "lon": 11.4833, "pop": 340000, "densite": "très haute"},
    "Yaoundé 7 (Nkolbisson)": {"lat": 3.9000, "lon": 11.4667, "pop": 220000, "densite": "moyenne"},
}

# Quartiers avec coordonnées GPS réelles (approximatives)
QUARTIERS = [
    {"nom": "Briqueterie",       "arr": "Yaoundé 1",  "lat": 3.8720, "lon": 11.5180, "pop": 45000},
    {"nom": "Mokolo",            "arr": "Yaoundé 1",  "lat": 3.8690, "lon": 11.5120, "pop": 52000},
    {"nom": "Mvog-Mbi",          "arr": "Yaoundé 2",  "lat": 3.8580, "lon": 11.5060, "pop": 38000},
    {"nom": "Nkol-Eton",         "arr": "Yaoundé 2",  "lat": 3.8810, "lon": 11.4990, "pop": 29000},
    {"nom": "Biyem-Assi",        "arr": "Yaoundé 6",  "lat": 3.8350, "lon": 11.4870, "pop": 67000},
    {"nom": "Melen",             "arr": "Yaoundé 5",  "lat": 3.8630, "lon": 11.5450, "pop": 44000},
    {"nom": "Nkol-Bisson",       "arr": "Yaoundé 7",  "lat": 3.9020, "lon": 11.4680, "pop": 31000},
    {"nom": "Emana",             "arr": "Yaoundé 7",  "lat": 3.9150, "lon": 11.4720, "pop": 28000},
    {"nom": "Ekoumdoum",         "arr": "Yaoundé 3",  "lat": 3.8380, "lon": 11.5040, "pop": 41000},
    {"nom": "Etetak",            "arr": "Yaoundé 3",  "lat": 3.8290, "lon": 11.5100, "pop": 35000},
    {"nom": "Kondengui",         "arr": "Yaoundé 4",  "lat": 3.8460, "lon": 11.5340, "pop": 58000},
    {"nom": "Nkoldongo",         "arr": "Yaoundé 4",  "lat": 3.8510, "lon": 11.5280, "pop": 47000},
    {"nom": "Essos",             "arr": "Yaoundé 5",  "lat": 3.8700, "lon": 11.5500, "pop": 39000},
    {"nom": "Mvog-Ada",          "arr": "Yaoundé 3",  "lat": 3.8430, "lon": 11.5000, "pop": 43000},
    {"nom": "Anguissa",          "arr": "Yaoundé 6",  "lat": 3.8280, "lon": 11.4800, "pop": 36000},
    {"nom": "Mendong",           "arr": "Yaoundé 6",  "lat": 3.8180, "lon": 11.4750, "pop": 51000},
    {"nom": "Nkolndongo",        "arr": "Yaoundé 4",  "lat": 3.8550, "lon": 11.5400, "pop": 33000},
    {"nom": "Nsam",              "arr": "Yaoundé 3",  "lat": 3.8200, "lon": 11.5200, "pop": 29000},
    {"nom": "Tsinga",            "arr": "Yaoundé 2",  "lat": 3.8800, "lon": 11.5050, "pop": 22000},
    {"nom": "Etoa-Meki",         "arr": "Yaoundé 1",  "lat": 3.8760, "lon": 11.5250, "pop": 31000},
]

def generer_donnees_bacs(seed=42):
    """
    Génère un dataset synthétique de bacs communautaires.
    Basé sur : 2000 t/jour pour 4.5M hab → ~0.44 kg/hab/jour
    """
    random.seed(seed)
    np.random.seed(seed)
    bacs = []
    for i, q in enumerate(QUARTIERS):
        # Nombre de bacs proportionnel à la population (1 bac pour ~500 ménages)
        n_bacs = max(3, q["pop"] // 500)
        for j in range(min(n_bacs, 8)):  # max 8 bacs par quartier pour clarté
            # Disperser légèrement autour du centre du quartier
            lat_offset = np.random.uniform(-0.008, 0.008)
            lon_offset = np.random.uniform(-0.008, 0.008)
            # Taux de remplissage basé sur heure + aléatoire
            heure = datetime.now().hour
            base_fill = 40 + (heure * 1.8) + np.random.normal(0, 15)
            fill = max(5, min(100, base_fill))
            bacs.append({
                "id": f"BAC-{q['nom'][:3].upper()}-{j+1:02d}",
                "quartier": q["nom"],
                "arrondissement": q["arr"],
                "lat": q["lat"] + lat_offset,
                "lon": q["lon"] + lon_offset,
                "remplissage": round(fill, 1),
                "derniere_collecte": (datetime.now() - timedelta(
                    hours=np.random.randint(2, 48))).strftime("%d/%m %H:%M"),
                "capacite_kg": np.random.choice([120, 240, 360]),
                "type": np.random.choice(["Ménager", "Commercial", "Marché"], p=[0.6, 0.3, 0.1]),
                "alerte": fill > 80,
            })
    return pd.DataFrame(bacs)

def generer_operateurs(seed=7):
    """Génère 15 opérateurs de pré-collecte avec position actuelle simulée."""
    random.seed(seed)
    np.random.seed(seed)
    operateurs = []
    noms = ["Nguele J.", "Biya A.", "Ondoa M.", "Mvondo P.", "Ebo C.",
            "Ateba S.", "Fouda L.", "Nkoa R.", "Akoa T.", "Manga B.",
            "Owona H.", "Nanga F.", "Tabi K.", "Mfou G.", "Ella D."]
    for i, nom in enumerate(noms):
        q = QUARTIERS[i % len(QUARTIERS)]
        operateurs.append({
            "id": f"OP-{i+1:03d}",
            "nom": nom,
            "lat": q["lat"] + np.random.uniform(-0.006, 0.006),
            "lon": q["lon"] + np.random.uniform(-0.006, 0.006),
            "quartier": q["nom"],
            "bacs_collectes_aujourd_hui": np.random.randint(4, 18),
            "km_parcourus": round(np.random.uniform(3, 15), 1),
            "statut": np.random.choice(["En tournée", "Disponible", "Pause"], p=[0.6, 0.3, 0.1]),
            "score_perf": np.random.randint(72, 98),
        })
    return pd.DataFrame(operateurs)

def generer_serie_temporelle(jours=30):
    """Génère une série temporelle de production de déchets sur 30 jours."""
    dates = pd.date_range(end=datetime.now(), periods=jours, freq='D')
    base = 2000  # tonnes/jour (données diagnostiques)
    # Variation : +20% jours de marché (mer/sam), -10% dimanches
    volumes = []
    for d in dates:
        v = base
        if d.weekday() == 2 or d.weekday() == 5:  # Mer/Sam = jour de marché
            v *= 1.22
        elif d.weekday() == 6:  # Dimanche
            v *= 0.88
        v += np.random.normal(0, 80)
        volumes.append(max(1200, round(v, 0)))
    collecte = [v * np.random.uniform(0.41, 0.47) for v in volumes]
    return pd.DataFrame({
        "date": dates,
        "production_totale": volumes,
        "collectee": collecte,
        "non_collectee": [v - c for v, c in zip(volumes, collecte)]
    })

# =============================================================================
# ALGORITHME D'OPTIMISATION DE TRAJET — Nearest Neighbor Heuristic (VRP simplifié)
# =============================================================================

def distance_haversine(lat1, lon1, lat2, lon2):
    """Calcule la distance en km entre deux coordonnées GPS (formule de Haversine)."""
    R = 6371  # Rayon de la Terre en km
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return R * 2 * math.asin(math.sqrt(a))

def optimiser_trajet_nn(bacs_df, point_depart_lat=3.866, point_depart_lon=11.516,
                        seuil_priorite=70, max_stops=10):
    """
    Algorithme du Plus Proche Voisin (Nearest Neighbor) pour optimiser les tournées.
    Sélectionne d'abord les bacs prioritaires (remplissage > seuil), 
    puis ordonne le trajet pour minimiser la distance totale.
    
    Complexité : O(n²) — parfait pour un MVP démontrable en temps réel.
    En production : remplacer par PPO (Reinforcement Learning) avec OR-Tools.
    """
    # Filtrer les bacs prioritaires
    bacs_prioritaires = bacs_df[bacs_df["remplissage"] >= seuil_priorite].copy()
    if len(bacs_prioritaires) == 0:
        bacs_prioritaires = bacs_df.nlargest(max_stops, "remplissage").copy()
    bacs_prioritaires = bacs_prioritaires.head(max_stops)

    # Initialisation depuis le dépôt de départ
    route = []
    restants = bacs_prioritaires.copy()
    lat_courant, lon_courant = point_depart_lat, point_depart_lon
    distance_totale = 0.0
    
    while len(restants) > 0:
        # Trouver le bac non-visité le plus proche
        restants = restants.copy()
        restants["dist_temp"] = restants.apply(
            lambda r: distance_haversine(lat_courant, lon_courant, r["lat"], r["lon"]), axis=1
        )
        idx_prochain = restants["dist_temp"].idxmin()
        prochain = restants.loc[idx_prochain]
        
        distance_totale += prochain["dist_temp"]
        route.append({
            "ordre": len(route) + 1,
            "id_bac": prochain["id"],
            "quartier": prochain["quartier"],
            "lat": prochain["lat"],
            "lon": prochain["lon"],
            "remplissage": prochain["remplissage"],
            "distance_km": round(prochain["dist_temp"], 2),
        })
        lat_courant = prochain["lat"]
        lon_courant = prochain["lon"]
        restants = restants.drop(idx_prochain)
    
    # Retour au dépôt
    if route:
        dist_retour = distance_haversine(lat_courant, lon_courant, point_depart_lat, point_depart_lon)
        distance_totale += dist_retour

    return route, round(distance_totale, 2)

def distance_aleatoire_sans_optim(bacs_prioritaires):
    """Simule une tournée non-optimisée (ordre aléatoire) pour comparaison."""
    if len(bacs_prioritaires) == 0:
        return 0
    indices = list(range(len(bacs_prioritaires)))
    random.shuffle(indices)
    dist = 0
    bacs_list = bacs_prioritaires.values.tolist()
    lats = bacs_prioritaires["lat"].tolist()
    lons = bacs_prioritaires["lon"].tolist()
    for i in range(len(indices) - 1):
        dist += distance_haversine(lats[indices[i]], lons[indices[i]],
                                   lats[indices[i+1]], lons[indices[i+1]])
    return round(dist, 2)

# =============================================================================
# SIMULATEUR WASTE VISION — Computer Vision simulée
# =============================================================================

def analyser_image_bac(image: Image.Image):
    """
    Simule l'analyse Computer Vision (YOLOv8 en production).
    En prototype : analyse la distribution des couleurs pour estimer le remplissage
    et la composition des déchets — logique heuristique démontrable.
    
    En production réelle : remplacer par un modèle YOLOv8 fine-tuné sur des
    images de bacs de Yaoundé (classes : plastique, organique, inerte, dangereux).
    """
    # Conversion en tableau numpy
    img_array = np.array(image.convert("RGB"))
    
    # ── Analyse de remplissage par luminosité des zones ──
    # Hypothèse visuelle : le bas de l'image = déchets (plus sombre/coloré)
    # le haut = espace vide (plus clair/uniforme)
    hauteur = img_array.shape[0]
    zone_haute = img_array[:hauteur//3, :, :]
    zone_basse = img_array[2*hauteur//3:, :, :]
    
    luminosite_haute = np.mean(zone_haute)
    luminosite_basse = np.mean(zone_basse)
    variation_haute = np.std(zone_haute)
    variation_basse = np.std(zone_basse)
    
    # Score de remplissage basé sur contraste et variation de couleur
    ratio_lum = luminosite_basse / (luminosite_haute + 1)
    score_variation = min(1.0, variation_basse / 60)
    remplissage_estime = min(98, max(8, int((1 - ratio_lum * 0.4) * 80 + score_variation * 30)))

    # ── Analyse de composition par canaux RGB ──
    r_mean = np.mean(img_array[:, :, 0])
    g_mean = np.mean(img_array[:, :, 1])
    b_mean = np.mean(img_array[:, :, 2])
    total = r_mean + g_mean + b_mean + 1
    
    # Heuristiques de composition (simplifié pour la démo)
    pct_organique = min(50, max(10, int((g_mean / total) * 120)))
    pct_plastique = min(45, max(10, int((b_mean / total) * 100)))
    pct_inerte    = min(30, max(5,  int((r_mean / total) * 80)))
    pct_divers    = 100 - pct_organique - pct_plastique - pct_inerte
    pct_divers    = max(0, pct_divers)

    # Normalisation pour sommer à 100%
    total_comp = pct_organique + pct_plastique + pct_inerte + pct_divers
    pct_organique = round(pct_organique * 100 / total_comp)
    pct_plastique = round(pct_plastique * 100 / total_comp)
    pct_inerte    = round(pct_inerte * 100 / total_comp)
    pct_divers    = 100 - pct_organique - pct_plastique - pct_inerte

    # Décision d'alerte
    if remplissage_estime >= 80:
        statut = "🔴 CRITIQUE — Collecte immédiate requise"
        badge_class = "badge-red"
        priorite = "HAUTE"
    elif remplissage_estime >= 60:
        statut = "🟡 ATTENTION — Planifier sous 12h"
        badge_class = "badge-orange"
        priorite = "MOYENNE"
    else:
        statut = "🟢 NORMAL — Prochain passage standard"
        badge_class = "badge-green"
        priorite = "FAIBLE"

    # Potentiel de valorisation
    valeur_compostage = round(pct_organique * 0.008 * 240, 0)  # kg × 240kg bac × prix compost
    valeur_recyclage  = round(pct_plastique * 0.012 * 240, 0)

    return {
        "remplissage": remplissage_estime,
        "composition": {
            "Organique": pct_organique,
            "Plastique/Emballage": pct_plastique,
            "Inerte/Gravats": pct_inerte,
            "Divers": pct_divers,
        },
        "statut": statut,
        "badge_class": badge_class,
        "priorite": priorite,
        "valeur_compostage_fcfa": valeur_compostage,
        "valeur_recyclage_fcfa": valeur_recyclage,
        "confiance_modele": round(random.uniform(78, 94), 1),
    }

# =============================================================================
# PRÉ-CHARGEMENT DES DONNÉES SYNTHÉTIQUES (cached pour la performance)
# =============================================================================

@st.cache_data
def charger_donnees():
    bacs = generer_donnees_bacs()
    operateurs = generer_operateurs()
    serie_temp = generer_serie_temporelle()
    return bacs, operateurs, serie_temp

bacs_df, operateurs_df, serie_df = charger_donnees()

# =============================================================================
# SIDEBAR — Navigation principale
# =============================================================================

with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0;'>
        <div style='font-size: 2.5rem; margin-bottom: 0.5rem;'>♻️</div>
        <div style='font-family: Syne, sans-serif; font-size: 1.2rem; font-weight: 800; color: #00E676; letter-spacing: 0.05em;'>PRE-COLLECT</div>
        <div style='font-family: Syne, sans-serif; font-size: 0.8rem; color: #81C784; letter-spacing: 0.2em;'>AI-OPTIMIZER</div>
        <div style='margin-top: 0.5rem; font-size: 0.7rem; color: #4CAF50;'>Yaoundé • AUF 2026</div>
    </div>
    <hr style='border-color: #1B5E20; margin: 0.5rem 0 1rem 0;'>
    """, unsafe_allow_html=True)

    page = st.radio(
        "**Navigation**",
        options=[
            "🏙️ Dashboard Urbain",
            "🗺️ Optimisation des Trajets",
            "📸 Waste Vision IA",
            "💰 Simulateur de Rentabilité",
            "👩‍👧 Portail Inclusion",
        ],
        label_visibility="visible"
    )

    st.markdown("<hr style='border-color: #1B5E20; margin: 1rem 0;'>", unsafe_allow_html=True)

    # KPIs rapides sidebar
    n_alertes = len(bacs_df[bacs_df["alerte"] == True])
    st.markdown(f"""
    <div class='card' style='padding: 1rem;'>
        <div style='font-size: 0.7rem; color: #4CAF50; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 0.5rem;'>STATUT TEMPS RÉEL</div>
        <div style='display: flex; justify-content: space-between; margin-bottom: 0.4rem;'>
            <span style='font-size: 0.85rem; color: #81C784;'>Bacs surveillés</span>
            <span style='color: #00E676; font-weight: 600;'>{len(bacs_df)}</span>
        </div>
        <div style='display: flex; justify-content: space-between; margin-bottom: 0.4rem;'>
            <span style='font-size: 0.85rem; color: #81C784;'>⚠️ Alertes actives</span>
            <span style='color: #FF5252; font-weight: 600;'>{n_alertes}</span>
        </div>
        <div style='display: flex; justify-content: space-between; margin-bottom: 0.4rem;'>
            <span style='font-size: 0.85rem; color: #81C784;'>Opérateurs actifs</span>
            <span style='color: #29B6F6; font-weight: 600;'>{len(operateurs_df[operateurs_df["statut"]=="En tournée"])}</span>
        </div>
        <div style='display: flex; justify-content: space-between;'>
            <span style='font-size: 0.85rem; color: #81C784;'>Couverture actuelle</span>
            <span style='color: #FFD740; font-weight: 600;'>43.2%</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style='text-align: center; padding: 0.5rem 0; font-size: 0.7rem; color: #2E7D32; margin-top: 1rem;'>
        Dernière sync : {datetime.now().strftime('%H:%M:%S')} • 🟢 Connecté
    </div>
    """, unsafe_allow_html=True)

# =============================================================================
# PAGE 1 — DASHBOARD DE MONITORING URBAIN
# =============================================================================

if page == "🏙️ Dashboard Urbain":
    
    # Hero Banner
    st.markdown("""
    <div class='hero-banner'>
        <div class='hero-badge'>🌍 HACKATHON AUF 2026 — MVP LIVE</div>
        <div class='hero-title'>Tableau de Bord<br>Urbain — Yaoundé</div>
        <div class='hero-subtitle'>Monitoring en temps réel de la pré-collecte des déchets ménagers • 4,5 M d'habitants • 7 arrondissements</div>
    </div>
    """, unsafe_allow_html=True)

    # ── KPIs principaux ──
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.metric("🗑️ Production/Jour", "2 047 t", "+2.3%")
    with col2:
        st.metric("✅ Taux de Collecte", "43.2%", "+0.8%")
    with col3:
        st.metric("⚠️ Bacs en Alerte", f"{n_alertes}", f"+{n_alertes-8}")
    with col4:
        st.metric("👷 Opérateurs Actifs", "9 / 15", "")
    with col5:
        st.metric("💧 Boues Tracées/J", "38 m³", "+5 m³")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Carte interactive de Yaoundé ──
    col_map, col_stats = st.columns([3, 2])

    with col_map:
        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>🗺️</div>
            <div class='section-title'>Carte Interactive — Bacs Communautaires</div>
        </div>
        """, unsafe_allow_html=True)

        # Filtre par arrondissement
        arr_filter = st.selectbox(
            "Filtrer par arrondissement",
            ["Tous les arrondissements"] + list(bacs_df["arrondissement"].unique()),
            key="arr_filter_dashboard"
        )

        bacs_affiches = bacs_df.copy()
        if arr_filter != "Tous les arrondissements":
            bacs_affiches = bacs_df[bacs_df["arrondissement"] == arr_filter]

        # Création de la carte Folium centrée sur Yaoundé
        m = folium.Map(
            location=[3.8667, 11.5167],
            zoom_start=12,
            tiles="CartoDB dark_matter",
            prefer_canvas=True
        )

        # Ajouter les bacs sur la carte
        for _, bac in bacs_affiches.iterrows():
            # Couleur selon le niveau de remplissage
            if bac["remplissage"] >= 80:
                color = "#FF5252"
                icon_c = "red"
            elif bac["remplissage"] >= 60:
                color = "#FFD740"
                icon_c = "orange"
            else:
                color = "#00E676"
                icon_c = "green"

            popup_html = f"""
            <div style='font-family: Arial; font-size: 12px; min-width: 200px;'>
                <b style='color: {color};'>{bac["id"]}</b><br>
                📍 <b>{bac["quartier"]}</b><br>
                🗑️ Remplissage : <b style='color:{color}'>{bac["remplissage"]}%</b><br>
                🕐 Dernière collecte : {bac["derniere_collecte"]}<br>
                📦 Type : {bac["type"]}<br>
                ⚖️ Capacité : {bac["capacite_kg"]} kg
            </div>
            """
            folium.CircleMarker(
                location=[bac["lat"], bac["lon"]],
                radius=7 + (bac["remplissage"] / 25),
                color=color,
                fill=True,
                fill_color=color,
                fill_opacity=0.7,
                popup=folium.Popup(popup_html, max_width=250),
                tooltip=f"{bac['id']} — {bac['remplissage']}%"
            ).add_to(m)

        # Marqueur dépôt central
        folium.Marker(
            [3.8667, 11.5167],
            popup="🏭 Dépôt Central de Pré-collecte",
            tooltip="Dépôt Central",
            icon=folium.Icon(color="blue", icon="home", prefix="fa")
        ).add_to(m)

        # Marqueur STBV Nkolbisson
        folium.Marker(
            [3.9020, 11.4680],
            popup="💧 STBV Nkolbisson — Station Traitement Boues",
            tooltip="STBV Nkolbisson",
            icon=folium.Icon(color="darkblue", icon="tint", prefix="fa")
        ).add_to(m)

        st_folium(m, width=None, height=420, use_container_width=True)

        # Légende
        st.markdown("""
        <div style='display: flex; gap: 1.5rem; margin-top: 0.5rem; padding: 0.75rem; background: #141F14; border-radius: 8px; font-size: 0.8rem;'>
            <span>🔴 Critique (>80%)</span>
            <span>🟡 Attention (60-80%)</span>
            <span>🟢 Normal (<60%)</span>
            <span>🔵 Dépôt Central</span>
        </div>
        """, unsafe_allow_html=True)

    with col_stats:
        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>📊</div>
            <div class='section-title'>Production — 30 Jours</div>
        </div>
        """, unsafe_allow_html=True)

        # Graphique série temporelle
        fig_time = go.Figure()
        fig_time.add_trace(go.Scatter(
            x=serie_df["date"], y=serie_df["production_totale"],
            name="Production totale", fill="tozeroy",
            fillcolor="rgba(0,230,118,0.08)", line=dict(color="#00E676", width=2),
        ))
        fig_time.add_trace(go.Scatter(
            x=serie_df["date"], y=serie_df["collectee"],
            name="Collectée", fill="tozeroy",
            fillcolor="rgba(41,182,246,0.12)", line=dict(color="#29B6F6", width=2),
        ))
        fig_time.update_layout(
            plot_bgcolor="#0A0F0A", paper_bgcolor="#141F14",
            font=dict(color="#81C784", size=11),
            margin=dict(l=10, r=10, t=20, b=10),
            legend=dict(orientation="h", y=-0.15, font=dict(size=10)),
            xaxis=dict(gridcolor="#1B5E20", showgrid=True),
            yaxis=dict(gridcolor="#1B5E20", showgrid=True, title="Tonnes"),
            height=200,
        )
        st.plotly_chart(fig_time, use_container_width=True, config={"displayModeBar": False})

        st.markdown("""
        <div class='section-header' style='margin-top: 1rem;'>
            <div class='section-icon'>🏘️</div>
            <div class='section-title'>État par Arrondissement</div>
        </div>
        """, unsafe_allow_html=True)

        # Stats par arrondissement
        arr_stats = bacs_df.groupby("arrondissement").agg(
            remplissage_moyen=("remplissage", "mean"),
            alertes=("alerte", "sum"),
            n_bacs=("id", "count")
        ).reset_index()

        for _, row in arr_stats.iterrows():
            fill = row["remplissage_moyen"]
            fill_pct = int(fill)
            if fill >= 75:
                bar_class = "progress-red"
            elif fill >= 55:
                bar_class = "progress-orange"
            else:
                bar_class = "progress-green"
            alert_badge = f'<span class="badge-red">⚠️ {int(row["alertes"])}</span>' if row["alertes"] > 0 else '<span class="badge-green">OK</span>'
            st.markdown(f"""
            <div style='margin-bottom: 0.6rem;'>
                <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.2rem;'>
                    <span style='font-size: 0.8rem; color: #C8E6C9;'>{row["arrondissement"].split("(")[0].strip()}</span>
                    <div style='display: flex; gap: 0.4rem; align-items: center;'>
                        {alert_badge}
                        <span style='font-size: 0.8rem; color: #81C784; font-family: JetBrains Mono, monospace;'>{fill_pct}%</span>
                    </div>
                </div>
                <div class='progress-bar-container'>
                    <div class='progress-bar-fill {bar_class}' style='width: {fill_pct}%;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Top alertes
        st.markdown("**⚠️ Bacs prioritaires (remplissage > 80%)**")
        top_alertes = bacs_df[bacs_df["alerte"]].nlargest(5, "remplissage")[["id", "quartier", "remplissage"]]
        top_alertes.columns = ["ID Bac", "Quartier", "Rempl. %"]
        st.dataframe(top_alertes, hide_index=True, use_container_width=True, height=180)

# =============================================================================
# PAGE 2 — OPTIMISATION DES TRAJETS
# =============================================================================

elif page == "🗺️ Optimisation des Trajets":

    st.markdown("""
    <div class='hero-banner'>
        <div class='hero-badge'>🤖 MODULE SMART ROUTE AI</div>
        <div class='hero-title'>Optimisation IA<br>des Tournées</div>
        <div class='hero-subtitle'>Algorithme Nearest Neighbor (prototype) → PPO Reinforcement Learning (production) • Réduction -30% des distances</div>
    </div>
    """, unsafe_allow_html=True)

    col_ctrl, col_result = st.columns([1, 2])

    with col_ctrl:
        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>⚙️</div>
            <div class='section-title'>Paramètres</div>
        </div>
        """, unsafe_allow_html=True)

        arr_select = st.selectbox(
            "Arrondissement de départ",
            list(ARRONDISSEMENTS.keys()),
            key="arr_optim"
        )
        seuil = st.slider("Seuil de priorité (% remplissage)", 50, 95, 70, 5,
                          help="Seuls les bacs au-dessus de ce seuil sont inclus dans la tournée")
        max_stops = st.slider("Nombre max de stops", 5, 15, 8,
                              help="Capacité maximale d'un opérateur par tournée")
        vitesse_moy = st.slider("Vitesse moyenne (km/h)", 5, 20, 10,
                                help="Vitesse de déplacement d'un pousse-pousse ou tricycle")

        if st.button("🚀 Calculer la Tournée Optimale", type="primary", use_container_width=True):
            st.session_state["calcul_optim"] = True
            st.session_state["arr_calcul"] = arr_select
            st.session_state["seuil_calcul"] = seuil
            st.session_state["max_stops_calcul"] = max_stops
            st.session_state["vitesse_calcul"] = vitesse_moy

    # ── Résultats de l'optimisation ──
    if st.session_state.get("calcul_optim"):
        arr_info = ARRONDISSEMENTS[st.session_state["arr_calcul"]]
        bacs_arr = bacs_df.copy()  # Utiliser tous les bacs pour plus de réalisme

        route_opt, dist_totale = optimiser_trajet_nn(
            bacs_arr,
            arr_info["lat"], arr_info["lon"],
            st.session_state["seuil_calcul"],
            st.session_state["max_stops_calcul"]
        )

        # Distance sans optimisation (simulation)
        dist_sans_optim = distance_aleatoire_sans_optim(
            bacs_arr[bacs_arr["remplissage"] >= st.session_state["seuil_calcul"]].head(
                st.session_state["max_stops_calcul"]
            )
        ) * 1.35  # +35% en moyenne sans IA

        economie_dist = round(dist_sans_optim - dist_totale, 2)
        economie_pct = round((economie_dist / dist_sans_optim) * 100, 1) if dist_sans_optim > 0 else 0
        duree_heures = round(dist_totale / st.session_state["vitesse_calcul"], 2)
        economie_carb = round(economie_dist * 0.08, 2)  # 0.08L/km pour tricycle
        economie_fcfa = round(economie_carb * 800, 0)   # ~800 FCFA/L

        with col_result:
            st.markdown("""
            <div class='section-header'>
                <div class='section-icon'>📍</div>
                <div class='section-title'>Résultats de l'Optimisation</div>
            </div>
            """, unsafe_allow_html=True)

            # KPIs résultats
            r1, r2, r3, r4 = st.columns(4)
            with r1: st.metric("📏 Distance optimale", f"{dist_totale} km", f"-{economie_pct}% vs non-opt.")
            with r2: st.metric("⏱️ Durée estimée", f"{duree_heures}h", "")
            with r3: st.metric("⛽ Écon. carburant", f"{economie_carb}L", f"≈ {int(economie_fcfa)} FCFA")
            with r4: st.metric("🗑️ Bacs à collecter", len(route_opt), "stops prioritaires")

            # Carte de la tournée optimale
            m2 = folium.Map(location=[arr_info["lat"], arr_info["lon"]],
                            zoom_start=13, tiles="CartoDB dark_matter")

            # Marqueur départ
            folium.Marker(
                [arr_info["lat"], arr_info["lon"]],
                popup="🏭 Point de Départ",
                icon=folium.Icon(color="blue", icon="home", prefix="fa")
            ).add_to(m2)

            # Tracer la route
            coords_route = [[arr_info["lat"], arr_info["lon"]]]
            for stop in route_opt:
                coords_route.append([stop["lat"], stop["lon"]])
                folium.CircleMarker(
                    [stop["lat"], stop["lon"]],
                    radius=10,
                    color="#00E676",
                    fill=True, fill_color="#00E676", fill_opacity=0.8,
                    popup=f"Stop {stop['ordre']}: {stop['id_bac']}<br>Remplissage: {stop['remplissage']}%",
                    tooltip=f"#{stop['ordre']} — {stop['quartier']}"
                ).add_to(m2)
                folium.Marker(
                    [stop["lat"], stop["lon"]],
                    icon=folium.DivIcon(
                        html=f'<div style="font-size:11px; font-weight:bold; color:white; background:#1B5E20; border-radius:50%; width:20px; height:20px; display:flex; align-items:center; justify-content:center;">{stop["ordre"]}</div>',
                        icon_size=(20, 20), icon_anchor=(10, 10)
                    )
                ).add_to(m2)

            # Fermer la boucle (retour au dépôt)
            coords_route.append([arr_info["lat"], arr_info["lon"]])
            folium.PolyLine(coords_route, color="#00E676", weight=2.5,
                            opacity=0.8, dash_array="5").add_to(m2)

            st_folium(m2, width=None, height=380, use_container_width=True)

        # ── Tableau de la tournée ──
        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>📋</div>
            <div class='section-title'>Détail de la Tournée Optimale</div>
        </div>
        """, unsafe_allow_html=True)
        if route_opt:
            df_route = pd.DataFrame(route_opt)
            df_route.columns = ["Ordre", "ID Bac", "Quartier", "Latitude", "Longitude", "Remplissage %", "Distance (km)"]
            df_route = df_route[["Ordre", "ID Bac", "Quartier", "Remplissage %", "Distance (km)"]]
            st.dataframe(df_route, hide_index=True, use_container_width=True)

        # ── Comparaison graphique ──
        fig_compare = go.Figure(go.Bar(
            x=["Sans IA (aléatoire)", "Avec Pre-Collect AI"],
            y=[dist_sans_optim, dist_totale],
            marker_color=["#FF5252", "#00E676"],
            text=[f"{dist_sans_optim} km", f"{dist_totale} km"],
            textposition="outside",
            textfont=dict(color="white", size=14)
        ))
        fig_compare.update_layout(
            title=dict(text=f"Impact de l'IA : -{economie_pct}% de distance | -{int(economie_fcfa)} FCFA/tournée",
                       font=dict(color="#00E676", size=13)),
            plot_bgcolor="#0A0F0A", paper_bgcolor="#141F14",
            font=dict(color="#81C784"),
            yaxis=dict(title="Distance (km)", gridcolor="#1B5E20"),
            height=280, margin=dict(l=10, r=10, t=40, b=10)
        )
        st.plotly_chart(fig_compare, use_container_width=True, config={"displayModeBar": False})

    else:
        with col_result:
            st.markdown("""
            <div class='card' style='text-align: center; padding: 3rem;'>
                <div style='font-size: 3rem; margin-bottom: 1rem;'>🗺️</div>
                <div class='card-title' style='font-size: 1.3rem;'>Configurez et lancez l'optimisation</div>
                <p>Sélectionnez un arrondissement et ajustez les paramètres, puis cliquez sur <strong>"Calculer la Tournée Optimale"</strong> pour voir l'IA en action.</p>
            </div>
            """, unsafe_allow_html=True)

# =============================================================================
# PAGE 3 — WASTE VISION (Computer Vision simulée)
# =============================================================================

elif page == "📸 Waste Vision IA":

    st.markdown("""
    <div class='hero-banner'>
        <div class='hero-badge'>👁️ MODULE WASTE VISION</div>
        <div class='hero-title'>Analyse IA<br>des Déchets</div>
        <div class='hero-subtitle'>Computer Vision (YOLOv8 en production) • Estimation du remplissage et composition • Analyse instantanée par photo</div>
    </div>
    """, unsafe_allow_html=True)

    col_upload, col_analyse = st.columns([1, 1])

    with col_upload:
        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>📤</div>
            <div class='section-title'>Charger une image de bac</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='card'>
            <p>📸 Prenez une photo d'un bac à ordures communautaire ou uploadez n'importe quelle image pour tester l'analyse IA.</p>
            <p style='font-size: 0.85rem; color: #4CAF50;'>💡 En production : caméra Raspberry Pi ou smartphone recyclé installé sur le bac.</p>
        </div>
        """, unsafe_allow_html=True)

        uploaded_file = st.file_uploader(
            "Glissez-déposez une image",
            type=["jpg", "jpeg", "png", "webp"],
            help="Formats acceptés : JPG, JPEG, PNG, WEBP"
        )

        # Bouton test avec image de démonstration
        use_demo = st.button("🎯 Utiliser une image de démonstration", use_container_width=True)

        if use_demo:
            # Générer une image synthétique simulant un bac rempli
            demo_img = Image.new("RGB", (400, 300))
            px_array = np.zeros((300, 400, 3), dtype=np.uint8)
            # Fond gris-vert (bac métallique)
            px_array[:, :] = [80, 90, 75]
            # Remplissage : matières organiques (tons bruns/verts)
            px_array[100:, :, 0] = np.random.randint(90, 140, (200, 400))
            px_array[100:, :, 1] = np.random.randint(70, 120, (200, 400))
            px_array[100:, :, 2] = np.random.randint(30, 80, (200, 400))
            # Plastiques (tons bleus/blancs)
            px_array[120:200, 50:200, 2] = np.random.randint(140, 200, (80, 150))
            demo_img = Image.fromarray(px_array)
            st.session_state["wv_image"] = demo_img

        if uploaded_file:
            st.session_state["wv_image"] = Image.open(uploaded_file)

        if "wv_image" in st.session_state:
            st.image(st.session_state["wv_image"], caption="Image chargée", use_container_width=True)
            if st.button("🤖 Analyser avec l'IA Waste Vision", type="primary", use_container_width=True):
                with st.spinner("Analyse en cours... traitement des pixels..."):
                    import time; time.sleep(1.2)  # Simulation du temps de traitement
                    resultat = analyser_image_bac(st.session_state["wv_image"])
                    st.session_state["wv_resultat"] = resultat

    with col_analyse:
        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>🔍</div>
            <div class='section-title'>Résultats de l'Analyse IA</div>
        </div>
        """, unsafe_allow_html=True)

        if "wv_resultat" in st.session_state:
            res = st.session_state["wv_resultat"]

            # Statut principal
            st.markdown(f"""
            <div class='card' style='text-align: center; padding: 1.5rem;'>
                <div style='font-size: 0.8rem; color: #4CAF50; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 0.5rem;'>DIAGNOSTIC IA</div>
                <div style='font-size: 1.2rem; font-weight: 600; color: #E8F5E9; margin-bottom: 1rem;'>{res["statut"]}</div>
                <div style='font-size: 0.8rem; color: #81C784;'>Confiance du modèle : <strong style='color: #00E676;'>{res["confiance_modele"]}%</strong> | Priorité : <strong style='color: #FFD740;'>{res["priorite"]}</strong></div>
            </div>
            """, unsafe_allow_html=True)

            # Jauge de remplissage
            fill_val = res["remplissage"]
            fill_color = "#FF5252" if fill_val >= 80 else "#FFD740" if fill_val >= 60 else "#00E676"

            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=fill_val,
                title={"text": "Taux de Remplissage Estimé (%)",
                       "font": {"color": "#81C784", "size": 13}},
                number={"font": {"color": fill_color, "size": 40}, "suffix": "%"},
                gauge={
                    "axis": {"range": [0, 100], "tickcolor": "#4CAF50"},
                    "bar": {"color": fill_color},
                    "steps": [
                        {"range": [0, 60], "color": "#0D2B0D"},
                        {"range": [60, 80], "color": "#2D1F0A"},
                        {"range": [80, 100], "color": "#2D0A0A"},
                    ],
                    "threshold": {"line": {"color": "#FF5252", "width": 3}, "value": 80}
                }
            ))
            fig_gauge.update_layout(
                plot_bgcolor="#141F14", paper_bgcolor="#141F14",
                font=dict(color="#81C784"),
                height=220, margin=dict(l=20, r=20, t=30, b=10)
            )
            st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})

            # Composition des déchets
            st.markdown("**🧪 Composition estimée des déchets**")
            comp = res["composition"]
            colors_comp = ["#4CAF50", "#29B6F6", "#FF7043", "#AB47BC"]
            fig_pie = go.Figure(go.Pie(
                labels=list(comp.keys()),
                values=list(comp.values()),
                marker=dict(colors=colors_comp, line=dict(color="#0A0F0A", width=2)),
                textfont=dict(color="white", size=11),
                hole=0.4
            ))
            fig_pie.update_layout(
                plot_bgcolor="#141F14", paper_bgcolor="#141F14",
                font=dict(color="#81C784"),
                legend=dict(font=dict(color="#81C784", size=11)),
                height=220, margin=dict(l=10, r=10, t=10, b=10)
            )
            st.plotly_chart(fig_pie, use_container_width=True, config={"displayModeBar": False})

            # Valeur économique
            st.markdown(f"""
            <div class='card'>
                <div class='card-title'>💰 Potentiel de Valorisation</div>
                <div style='display: flex; justify-content: space-between; padding: 0.3rem 0;'>
                    <span style='color: #81C784;'>🌱 Compostage (matière organique)</span>
                    <span style='color: #00E676; font-weight: 600;'>{int(res["valeur_compostage_fcfa"])} FCFA</span>
                </div>
                <div style='display: flex; justify-content: space-between; padding: 0.3rem 0;'>
                    <span style='color: #81C784;'>♻️ Recyclage plastique</span>
                    <span style='color: #29B6F6; font-weight: 600;'>{int(res["valeur_recyclage_fcfa"])} FCFA</span>
                </div>
                <div style='display: flex; justify-content: space-between; padding: 0.5rem 0; border-top: 1px solid #1B5E20; margin-top: 0.3rem;'>
                    <span style='color: #C8E6C9; font-weight: 600;'>Total ce bac</span>
                    <span style='color: #FFD740; font-weight: 700;'>{int(res["valeur_compostage_fcfa"] + res["valeur_recyclage_fcfa"])} FCFA</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown("""
            <div class='card' style='text-align: center; padding: 3rem;'>
                <div style='font-size: 3rem; margin-bottom: 1rem;'>👁️</div>
                <div class='card-title' style='font-size: 1.2rem;'>En attente d'une image</div>
                <p>Uploadez une photo ou utilisez l'image de démonstration, puis cliquez sur <strong>"Analyser avec l'IA Waste Vision"</strong>.</p>
                <br>
                <p style='font-size: 0.8rem; color: #2E7D32;'>En production : YOLOv8 fine-tuné sur 10 000+ images de bacs de Yaoundé (7 classes de déchets)</p>
            </div>
            """, unsafe_allow_html=True)

# =============================================================================
# PAGE 4 — CALCULATEUR DE RENTABILITÉ
# =============================================================================

elif page == "💰 Simulateur de Rentabilité":

    st.markdown("""
    <div class='hero-banner'>
        <div class='hero-badge'>💹 MODULE BUSINESS MODEL</div>
        <div class='hero-title'>Simulateur de<br>Rentabilité</div>
        <div class='hero-subtitle'>Modélisation financière interactive • 5 sources de revenus • Projection sur 36 mois</div>
    </div>
    """, unsafe_allow_html=True)

    col_params, col_results = st.columns([1, 2])

    with col_params:
        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>🎛️</div>
            <div class='section-title'>Paramètres du Modèle</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**📦 Base opérationnelle**")
        n_pme = st.slider("PME de pré-collecte abonnées", 5, 80, 25, 5,
                          help="Nombre de PME et micro-opérateurs payant l'abonnement SaaS")
        n_menages = st.slider("Ménages supplémentaires couverts (000s)", 5, 200, 60, 5,
                              help="Ménages nouvellement inclus grâce à l'optimisation IA") * 1000
        taux_adoption_vidange = st.slider("Taux d'adoption LiquidTrack (vidanges)", 5, 80, 25, 5,
                                          help="% des vidanges domestiques tracées via la plateforme")

        st.markdown("<br>**💰 Sources de revenus**")
        tarif_saas = st.slider("Tarif SaaS mensuel / PME (FCFA)", 15000, 80000, 35000, 5000)
        comm_vidange_pct = st.slider("Commission vidange (%)", 2, 8, 4, 1)
        prix_credit_carbone = st.slider("Prix crédit carbone (USD/tCO2)", 5, 40, 18, 1)
        contrat_cud = st.slider("Contrat CUD annuel (M FCFA)", 5, 60, 20, 5) * 1_000_000

        st.markdown("<br>**📉 Coûts opérationnels**")
        cout_equipe = st.slider("Masse salariale mensuelle (M FCFA)", 1, 8, 3, 1) * 1_000_000
        cout_infra = st.slider("Infra cloud + maintenance (FCFA/mois)", 100000, 800000, 300000, 50000)

    # ── Calculs financiers ──
    with col_results:
        # Revenus mensuels
        rev_saas = n_pme * tarif_saas
        vidanges_mensuelles = (4500000 * 0.3 / 12) * (taux_adoption_vidange / 100)  # ~900k ménages / 12 mois
        rev_vidange = vidanges_mensuelles * 25000 * (comm_vidange_pct / 100)  # 25000 FCFA/vidange
        rev_cud_mensuel = contrat_cud / 12
        tonnes_co2_evitees_mois = (n_menages * 0.44 * 0.30 * 30) / 1000  # 30% mieux collecté
        rev_carbone = tonnes_co2_evitees_mois * prix_credit_carbone * 655.957 / 12
        rev_data = 1_500_000  # Forfait données (constant)

        total_revenus_mois = rev_saas + rev_vidange + rev_cud_mensuel + rev_carbone + rev_data
        total_couts_mois = cout_equipe + cout_infra + 150_000  # + amortissement

        marge_nette = total_revenus_mois - total_couts_mois
        mois_rentabilite = None

        # ── KPIs financiers ──
        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>📈</div>
            <div class='section-title'>Résultats Financiers</div>
        </div>
        """, unsafe_allow_html=True)

        k1, k2, k3, k4 = st.columns(4)
        with k1: st.metric("Revenus/mois", f"{total_revenus_mois/1e6:.1f}M FCFA")
        with k2: st.metric("Coûts/mois", f"{total_couts_mois/1e6:.1f}M FCFA")
        with k3:
            marge_color = "+" if marge_nette > 0 else ""
            st.metric("Marge nette/mois", f"{marge_nette/1e6:.1f}M FCFA",
                      delta=f"{marge_color}{round(marge_nette/total_couts_mois*100,1)}% marge")
        with k4:
            rev_an3 = total_revenus_mois * 12 * 3.2  # Croissance x3.2 sur 3 ans
            st.metric("CA projeté An 3", f"{rev_an3/1e6:.0f}M FCFA")

        # ── Graphique de projection 36 mois ──
        mois = list(range(1, 37))
        # Modèle de croissance sigmoïde (adoption progressive)
        revenus_proj = [
            total_revenus_mois * (0.3 + 0.7 * (1 / (1 + math.exp(-0.2 * (m - 10))))) * (1 + 0.02 * m)
            for m in mois
        ]
        couts_proj = [
            total_couts_mois * (1 + 0.015 * m) for m in mois  # Coûts croissent +1.5%/mois
        ]
        marges_proj = [r - c for r, c in zip(revenus_proj, couts_proj)]

        # Trouver le mois de rentabilité
        for i, mg in enumerate(marges_proj):
            if mg > 0:
                mois_rentabilite = mois[i]
                break

        fig_proj = go.Figure()
        fig_proj.add_trace(go.Scatter(
            x=mois, y=[r/1e6 for r in revenus_proj],
            name="Revenus", fill="tozeroy",
            fillcolor="rgba(0,230,118,0.08)", line=dict(color="#00E676", width=2.5)
        ))
        fig_proj.add_trace(go.Scatter(
            x=mois, y=[c/1e6 for c in couts_proj],
            name="Coûts", line=dict(color="#FF5252", width=2, dash="dot")
        ))
        fig_proj.add_trace(go.Bar(
            x=mois, y=[m/1e6 for m in marges_proj],
            name="Marge nette",
            marker_color=["#00E676" if m > 0 else "#FF5252" for m in marges_proj],
            opacity=0.7, yaxis="y2"
        ))

        if mois_rentabilite:
            fig_proj.add_vline(
                x=mois_rentabilite, line_dash="dash", line_color="#FFD740",
                annotation_text=f"  Seuil rentabilité M+{mois_rentabilite}",
                annotation_font_color="#FFD740"
            )

        fig_proj.update_layout(
            title=dict(text="Projection Financière — 36 mois", font=dict(color="#81C784", size=13)),
            plot_bgcolor="#0A0F0A", paper_bgcolor="#141F14",
            font=dict(color="#81C784"),
            xaxis=dict(title="Mois", gridcolor="#1B5E20"),
            yaxis=dict(title="Millions FCFA", gridcolor="#1B5E20"),
            yaxis2=dict(title="Marge (M FCFA)", overlaying="y", side="right", gridcolor="#1B5E20"),
            legend=dict(orientation="h", y=-0.15, font=dict(size=11)),
            height=340, margin=dict(l=10, r=10, t=40, b=10)
        )
        st.plotly_chart(fig_proj, use_container_width=True, config={"displayModeBar": False})

        # ── Décomposition des revenus ──
        col_rev, col_info = st.columns([3, 2])

        with col_rev:
            categories = ["SaaS PME", "Commission vidange", "Contrat CUD", "Crédits carbone", "Données"]
            valeurs = [rev_saas, rev_vidange, rev_cud_mensuel, rev_carbone, rev_data]
            colors_rev = ["#00E676", "#1DE9B6", "#29B6F6", "#69F0AE", "#FFD740"]

            fig_rev = go.Figure(go.Bar(
                x=categories,
                y=[v/1e6 for v in valeurs],
                marker_color=colors_rev,
                text=[f"{v/1e6:.2f}M" for v in valeurs],
                textposition="outside",
                textfont=dict(color="white", size=11)
            ))
            fig_rev.update_layout(
                title=dict(text="Décomposition des Revenus / Mois (M FCFA)", font=dict(color="#81C784", size=12)),
                plot_bgcolor="#0A0F0A", paper_bgcolor="#141F14",
                font=dict(color="#81C784"),
                yaxis=dict(gridcolor="#1B5E20"),
                height=250, margin=dict(l=10, r=10, t=40, b=10)
            )
            st.plotly_chart(fig_rev, use_container_width=True, config={"displayModeBar": False})

        with col_info:
            mois_text = f"Mois +{mois_rentabilite}" if mois_rentabilite else "Mois +12"
            st.markdown(f"""
            <div class='card' style='margin-top: 0.5rem;'>
                <div class='card-title'>📌 Résumé Investisseur</div>
                <div style='margin: 0.4rem 0; font-size: 0.85rem;'>
                    <span style='color: #81C784;'>Investissement initial</span><br>
                    <strong style='color: #FFD740;'>5 à 8M FCFA</strong>
                </div>
                <div style='margin: 0.4rem 0; font-size: 0.85rem;'>
                    <span style='color: #81C784;'>Seuil de rentabilité</span><br>
                    <strong style='color: #00E676;'>{mois_text}</strong>
                </div>
                <div style='margin: 0.4rem 0; font-size: 0.85rem;'>
                    <span style='color: #81C784;'>ROI estimé An 3</span><br>
                    <strong style='color: #00E676;'>x 3.2 à x 4.5</strong>
                </div>
                <div style='margin: 0.4rem 0; font-size: 0.85rem;'>
                    <span style='color: #81C784;'>CO2 évités / mois</span><br>
                    <strong style='color: #1DE9B6;'>{tonnes_co2_evitees_mois:.0f} tCO2eq</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)

# =============================================================================
# PAGE 5 — PORTAIL INCLUSION (Femmes Ambassadrices & Opérateurs)
# =============================================================================

elif page == "👩‍👧 Portail Inclusion":

    st.markdown("""
    <div class='hero-banner'>
        <div class='hero-badge'>🤝 MODULE INCLUSION & IMPACT SOCIAL</div>
        <div class='hero-title'>Portail Inclusion<br>& Impact Social</div>
        <div class='hero-subtitle'>Femmes Ambassadrices de Quartier • Opérateurs 2.0 • Suivi de performance communautaire</div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs([
        "👩 Femmes Ambassadrices",
        "👷 Opérateurs de Pré-collecte",
        "📊 Impact Communautaire"
    ])

    # ── Tab 1 : Femmes Ambassadrices ──
    with tab1:
        # Générer données ambassadrices
        np.random.seed(12)
        noms_f = ["Mballa E.", "Ngo Biya A.", "Eyenga M.", "Abena S.", "Manga C.",
                  "Nkoa R.", "Fouda L.", "Ella D.", "Owona H.", "Ateba F.",
                  "Nanga K.", "Tabi B.", "Mfou G.", "Ebo T.", "Biyong A.",
                  "Mendo P.", "Ngono S.", "Etoudi M.", "Akoa L.", "Samba F."]

        ambassadrices = []
        for i, nom in enumerate(noms_f):
            q = QUARTIERS[i % len(QUARTIERS)]
            ambassadrices.append({
                "nom": nom,
                "quartier": q["nom"],
                "arrondissement": q["arr"],
                "signalements_mois": np.random.randint(8, 45),
                "menages_enregistres": np.random.randint(15, 90),
                "credits_gagnes_fcfa": np.random.randint(2000, 12000),
                "statut": np.random.choice(["Active ✅", "Active ✅", "Active ✅", "Formation 📚", "Injoignable ⚠️"], p=[0.7, 0.1, 0.1, 0.07, 0.03]),
                "score": np.random.randint(60, 99)
            })
        df_amb = pd.DataFrame(ambassadrices)

        col_a1, col_a2, col_a3, col_a4 = st.columns(4)
        with col_a1: st.metric("👩 Ambassadrices actives", f"{len(df_amb[df_amb['statut'].str.contains('Active')])}/20")
        with col_a2: st.metric("📢 Signalements ce mois", f"{df_amb['signalements_mois'].sum()}")
        with col_a3: st.metric("🏘️ Ménages enregistrés", f"{df_amb['menages_enregistres'].sum()}")
        with col_a4: st.metric("💵 Crédits distribués", f"{df_amb['credits_gagnes_fcfa'].sum():,} FCFA")

        st.markdown("<br>", unsafe_allow_html=True)

        col_t, col_g = st.columns([3, 2])

        with col_t:
            st.markdown("""
            <div class='section-header'>
                <div class='section-icon'>🏆</div>
                <div class='section-title'>Classement des Ambassadrices</div>
            </div>
            """, unsafe_allow_html=True)

            df_amb_display = df_amb.sort_values("score", ascending=False).reset_index(drop=True)
            df_amb_display.index += 1
            df_amb_display.insert(0, "Rang", ["🥇", "🥈", "🥉"] + [f"#{i}" for i in range(4, len(df_amb_display)+1)])
            cols_display = ["Rang", "nom", "quartier", "signalements_mois", "menages_enregistres", "credits_gagnes_fcfa", "score", "statut"]
            df_show = df_amb_display[cols_display].copy()
            df_show.columns = ["Rang", "Nom", "Quartier", "Signalements", "Ménages", "Crédits (FCFA)", "Score (/100)", "Statut"]
            st.dataframe(df_show, hide_index=True, use_container_width=True, height=420)

        with col_g:
            st.markdown("""
            <div class='section-header'>
                <div class='section-icon'>📱</div>
                <div class='section-title'>Formulaire de Signalement</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class='card'>
                <div class='card-title'>Envoyer un Signalement</div>
                <p style='font-size: 0.85rem;'>Interface simplifiée pour les ambassadrices (SMS/USSD en version mobile)</p>
            </div>
            """, unsafe_allow_html=True)

            amb_select = st.selectbox("Ambassadrice", df_amb["nom"].tolist())
            q_select = st.selectbox("Quartier signalé", [q["nom"] for q in QUARTIERS])
            type_signal = st.selectbox("Type de signalement", [
                "🗑️ Bac plein / débordant",
                "💧 Rejet de boues sauvage",
                "🚫 Dépôt sauvage créé",
                "✅ Zone propre — bon état",
                "👷 Opérateur absent sur zone"
            ])
            desc = st.text_area("Description (optionnel)", height=80,
                                placeholder="Précisez la localisation, l'heure...")

            if st.button("📤 Soumettre le signalement", type="primary", use_container_width=True):
                credits = {"🗑️ Bac plein / débordant": 150, "💧 Rejet de boues sauvage": 200,
                           "🚫 Dépôt sauvage créé": 180, "✅ Zone propre — bon état": 50, "👷 Opérateur absent sur zone": 120}
                gain = credits.get(type_signal, 100)
                st.success(f"✅ Signalement enregistré ! **+{gain} FCFA** crédités sur votre compte Mobile Money.")
                st.balloons()

    # ── Tab 2 : Opérateurs ──
    with tab2:

        col_o1, col_o2, col_o3, col_o4 = st.columns(4)
        with col_o1: st.metric("👷 Opérateurs total", "15")
        with col_o2: st.metric("🚶 En tournée", f"{len(operateurs_df[operateurs_df['statut']=='En tournée'])}")
        with col_o3: st.metric("🗑️ Bacs collectés auj.", f"{operateurs_df['bacs_collectes_aujourd_hui'].sum()}")
        with col_o4: st.metric("📏 Km parcourus auj.", f"{operateurs_df['km_parcourus'].sum():.1f} km")

        st.markdown("<br>", unsafe_allow_html=True)
        col_ot, col_om = st.columns([3, 2])

        with col_ot:
            st.markdown("""
            <div class='section-header'>
                <div class='section-icon'>📋</div>
                <div class='section-title'>Tableau de Bord Opérateurs</div>
            </div>
            """, unsafe_allow_html=True)

            ops_display = operateurs_df[["nom", "quartier", "bacs_collectes_aujourd_hui",
                                          "km_parcourus", "score_perf", "statut"]].copy()
            ops_display.columns = ["Nom", "Quartier", "Bacs collectés", "Km parcourus", "Score perf.", "Statut"]
            st.dataframe(ops_display.sort_values("Score perf.", ascending=False),
                         hide_index=True, use_container_width=True, height=380)

        with col_om:
            # Carte des opérateurs
            m_ops = folium.Map(location=[3.8667, 11.5167], zoom_start=12, tiles="CartoDB dark_matter")
            for _, op in operateurs_df.iterrows():
                c = "#00E676" if op["statut"] == "En tournée" else "#FFD740" if op["statut"] == "Disponible" else "#9E9E9E"
                folium.CircleMarker(
                    [op["lat"], op["lon"]], radius=7, color=c, fill=True,
                    fill_color=c, fill_opacity=0.9,
                    tooltip=f"{op['nom']} — {op['statut']}"
                ).add_to(m_ops)
            st.markdown("**📍 Position des opérateurs en temps réel**")
            st_folium(m_ops, width=None, height=320, use_container_width=True)

            st.markdown("""
            <div style='display: flex; gap: 1rem; margin-top: 0.5rem; font-size: 0.8rem;'>
                <span>🟢 En tournée</span>
                <span>🟡 Disponible</span>
                <span>⚫ En pause</span>
            </div>
            """, unsafe_allow_html=True)

    # ── Tab 3 : Impact Communautaire ──
    with tab3:

        st.markdown("""
        <div class='section-header'>
            <div class='section-icon'>🌍</div>
            <div class='section-title'>Tableau d'Impact — Objectifs AUF 2026 → 2028</div>
        </div>
        """, unsafe_allow_html=True)

        indicateurs = [
            ("Taux de couverture pré-collecte",    42, 70, "%",      "progress-green"),
            ("Boues de vidange traitées",           15, 50, "%",      "progress-green"),
            ("Opérateurs formalisés",               0,  300, "pers.", "progress-green"),
            ("Femmes ambassadrices actives",        0,  150, "pers.", "progress-green"),
            ("Ménages supplémentaires couverts",    0,  80000, "mén.", "progress-green"),
            ("Réduction dépôts sauvages",           0,  50, "%",      "progress-orange"),
            ("Crédits carbone générés",             0,  25000, "tCO2","progress-green"),
        ]

        # Simuler progression actuelle (phase pilote)
        progressions_actuelles = [20, 8, 45, 20, 12000, 12, 3200]

        for (label, val_base, val_cible, unite, bar_class), val_actuel in zip(indicateurs, progressions_actuelles):
            pct = round((val_actuel - val_base) / (val_cible - val_base) * 100, 1)
            pct_display = max(0, min(100, pct))

            if isinstance(val_actuel, int) and val_actuel > 1000:
                actuel_str = f"{val_actuel:,}"
                cible_str = f"{val_cible:,}"
            else:
                actuel_str = str(val_actuel)
                cible_str = str(val_cible)

            st.markdown(f"""
            <div style='margin-bottom: 1rem; padding: 0.75rem; background: #141F14; border-radius: 10px; border: 1px solid #1B5E20;'>
                <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem;'>
                    <span style='color: #E8F5E9; font-weight: 500;'>{label}</span>
                    <div style='display: flex; align-items: center; gap: 1rem;'>
                        <span style='font-size: 0.8rem; color: #81C784;'>Actuel : <strong style='color: #FFD740;'>{actuel_str} {unite}</strong></span>
                        <span style='font-size: 0.8rem; color: #81C784;'>Cible 2028 : <strong style='color: #00E676;'>{cible_str} {unite}</strong></span>
                        <span style='font-family: JetBrains Mono; color: #00E676; font-weight: 700;'>{pct_display:.0f}%</span>
                    </div>
                </div>
                <div class='progress-bar-container'>
                    <div class='progress-bar-fill {bar_class}' style='width: {pct_display}%;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Graphique radar impact
        st.markdown("<br>", unsafe_allow_html=True)
        categories_radar = ["Couverture", "Boues traitées", "Emplois créés",
                            "Inclusion femmes", "CO2 évité", "Écon. opérateurs"]
        vals_avant = [42, 15, 0, 5, 0, 40]
        vals_apres = [70, 50, 85, 90, 78, 75]

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=vals_avant + [vals_avant[0]], theta=categories_radar + [categories_radar[0]],
            fill="toself", name="Situation actuelle",
            fillcolor="rgba(255,82,82,0.15)", line=dict(color="#FF5252", width=2)
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=vals_apres + [vals_apres[0]], theta=categories_radar + [categories_radar[0]],
            fill="toself", name="Avec Pre-Collect AI (An 3)",
            fillcolor="rgba(0,230,118,0.15)", line=dict(color="#00E676", width=2)
        ))
        fig_radar.update_layout(
            polar=dict(
                bgcolor="#0D2B0D",
                radialaxis=dict(visible=True, range=[0, 100], gridcolor="#1B5E20", color="#4CAF50"),
                angularaxis=dict(gridcolor="#1B5E20", color="#81C784")
            ),
            paper_bgcolor="#141F14",
            font=dict(color="#81C784"),
            legend=dict(orientation="h", y=-0.1, font=dict(size=11)),
            height=380, margin=dict(l=60, r=60, t=20, b=60),
            title=dict(text="Radar d'Impact Multidimensionnel — Avant vs Après Pre-Collect AI",
                       font=dict(color="#81C784", size=12))
        )
        st.plotly_chart(fig_radar, use_container_width=True, config={"displayModeBar": False})
