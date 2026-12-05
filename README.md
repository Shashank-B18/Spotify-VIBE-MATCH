# 🎧 Spotify VibeMatch — Hybrid Music Recommendation Engine

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-1DB954?style=for-the-badge&logo=streamlit&logoColor=white)](https://spotify-vibematch.streamlit.app)

🔗 **Try the Live App:** [https://spotify-vibematch.streamlit.app](https://spotify-vibematch.streamlit.app)

An end-to-end content-based music recommendation engine built across **81,343 unique Spotify tracks**, combining acoustic audio features with NLP metadata embeddings in a real-time Streamlit web application.

## 🧠 Architecture & Methodology
- **Data Engineering:** Deduplicated and cleaned 81,343 tracks across 114 genres with zero missing values.
- **Hybrid Feature Representation (`81,343 × 5,009` sparse matrix):**
  - **Sonic Profile (60% weight):** 9 Spotify acoustic features (`danceability`, `energy`, `valence`, `tempo`, `acousticness`, etc.) normalized via `MinMaxScaler`.
  - **Metadata Semantics (40% weight):** 5,000-feature `TfidfVectorizer` representations of artist, album, and genre tags.
- **Fast Similarity Retrieval:** Pre-normalized L2 sparse matrix dot products compute cosine similarity across all 81,343 tracks in **~5ms** per query.
- **Interactive UI:** Custom Spotify-inspired dark interface with real-time search filtering and interactive Plotly Sonic DNA radar charts.

## 📊 Offline Evaluation (200 Sampled Queries, Top-10)
| Scaler Strategy | Genre Precision@10 | Mean Cosine Similarity |
| :--- | :---: | :---: |
| `StandardScaler` (Baseline) | `0.418` | `0.916` |
| **`MinMaxScaler` (Final)** | **`0.970`** | **`0.944`** |

## 🛠️ Tech Stack
`Python` • `Pandas` • `NumPy` • `SciPy` • `Scikit-Learn` • `Plotly` • `Streamlit`
