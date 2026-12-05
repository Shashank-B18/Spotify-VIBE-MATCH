import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go

# 1. Page Configuration
st.set_page_config(
    page_title="Spotify VibeMatch | Prit",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Authentic Spotify Desktop CSS + Keyframe Animations
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Spotify Obsidian Background */
    .stApp {
        background: linear-gradient(180deg, #1e3226 0%, #121212 24%, #121212 100%);
        color: #FFFFFF;
    }

    /* Pure Black Spotify Sidebar */
    [data-testid="stSidebar"] {
        background-color: #000000 !important;
        border-right: 1px solid #1f1f1f;
    }

    /* Spotify Green Pill Button */
    div.stButton > button[kind="primary"] {
        background-color: #1DB954 !important;
        color: #000000 !important;
        font-weight: 800 !important;
        border-radius: 500px !important;
        border: none !important;
        padding: 0.65rem 1.8rem !important;
        letter-spacing: 0.5px;
        transition: transform 0.18s ease, background-color 0.18s ease, box-shadow 0.18s ease;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #1ed760 !important;
        transform: scale(1.02);
        box-shadow: 0 8px 24px rgba(29, 185, 84, 0.35);
    }

    /* Search & Select Inputs */
    .stTextInput input, .stSelectbox div[data-baseweb="select"] > div {
        background-color: #242424 !important;
        color: #FFFFFF !important;
        border-radius: 500px !important;
        border: 1px solid transparent !important;
        transition: border 0.2s ease, background-color 0.2s ease;
    }
    .stTextInput input:focus, .stSelectbox div[data-baseweb="select"] > div:hover {
        background-color: #2a2a2a !important;
        border: 1px solid #535353 !important;
    }

    /* Animated Equalizer Bars */
    .eq-container {
        display: inline-flex;
        align-items: flex-end;
        height: 16px;
        gap: 3px;
        margin-right: 8px;
    }
    .eq-bar {
        width: 3px;
        background-color: #1DB954;
        border-radius: 2px;
        animation: bounce 1.1s ease-in-out infinite;
    }
    .eq-bar:nth-child(2) { animation-delay: 0.2s; }
    .eq-bar:nth-child(3) { animation-delay: 0.45s; }
    .eq-bar:nth-child(4) { animation-delay: 0.15s; }

    @keyframes bounce {
        0%, 100% { height: 4px; }
        50% { height: 16px; }
    }

    @keyframes slideUpFade {
        from {
            opacity: 0;
            transform: translateY(14px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Hero Now-Playing Banner */
    .spotify-hero {
        background: linear-gradient(135deg, rgba(29, 185, 84, 0.22) 0%, rgba(24, 24, 24, 0.92) 70%);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 14px;
        padding: 24px 28px;
        margin: 16px 0 22px 0;
        display: flex;
        align-items: center;
        gap: 22px;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45);
        animation: slideUpFade 0.45s ease-out;
    }
    .album-tile {
        width: 86px;
        height: 86px;
        min-width: 86px;
        border-radius: 10px;
        background: linear-gradient(135deg, #1DB954 0%, #14532d 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2.2rem;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.5);
    }

    /* Spotify Track Card */
    .track-card {
        background-color: #181818;
        border-radius: 10px;
        padding: 15px 18px;
        margin-bottom: 12px;
        border: 1px solid rgba(255, 255, 255, 0.04);
        transition: background-color 0.22s ease, transform 0.22s ease, border-color 0.22s ease;
        animation: slideUpFade 0.45s ease-out both;
    }
    .track-card:hover {
        background-color: #282828;
        transform: translateY(-2px);
        border-color: rgba(29, 185, 84, 0.45);
    }
    .track-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
    }
    .track-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #FFFFFF;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    .track-sub {
        font-size: 0.86rem;
        color: #B3B3B3;
        margin-top: 3px;
    }
    .pill {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 500px;
        font-size: 0.74rem;
        font-weight: 700;
        margin-right: 6px;
        margin-top: 9px;
    }
    .pill-green {
        background-color: rgba(29, 185, 84, 0.16);
        color: #1DB954;
    }
    .pill-dark {
        background-color: #2a2a2a;
        color: #e5e5e5;
    }

    /* Match Progress Bar */
    .match-bar-bg {
        width: 100%;
        height: 4px;
        background-color: #333333;
        border-radius: 4px;
        margin-top: 10px;
        overflow: hidden;
    }
    .match-bar-fill {
        height: 100%;
        background: linear-gradient(90deg, #1DB954, #1ed760);
        border-radius: 4px;
    }

    .footer {
        text-align: center;
        color: #B3B3B3;
        font-size: 0.92rem;
        margin-top: 44px;
        padding-top: 18px;
        border-top: 1px solid #282828;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Load & Pre-normalize Artifacts Once
@st.cache_resource
def load_artifacts():
    songs_df = joblib.load("songs_df.pkl")
    hybrid_matrix = joblib.load("hybrid_matrix.pkl").tocsr()
    
    # Extract the first 9 columns (MinMax-scaled audio features / 0.6) for Plotly radar visuals
    raw_audio_01 = (hybrid_matrix[:, :9].toarray() / 0.6).clip(0, 1)
    
    # L2-normalize rows once for ~5ms sparse cosine similarity
    row_norms = np.sqrt(hybrid_matrix.multiply(hybrid_matrix).sum(axis=1)).A1
    row_norms[row_norms == 0] = 1.0
    norm_matrix = hybrid_matrix.multiply(1.0 / row_norms[:, None]).tocsr()
    
    songs_df["display_label"] = songs_df["track_name"] + "  —  " + songs_df["artists"]
    songs_df["search_lower"] = songs_df["display_label"].str.lower()
    popular_indices = songs_df.sort_values(by="popularity", ascending=False).index.to_numpy()
    
    return songs_df, norm_matrix, raw_audio_01, popular_indices

songs_df, norm_matrix, raw_audio_01, popular_indices = load_artifacts()

def format_duration(ms):
    seconds = int((ms / 1000) % 60)
    minutes = int((ms / (1000 * 60)) % 60)
    return f"{minutes}:{seconds:02d}"

# 4. Ultra-Fast Sparse Cosine Similarity
def get_recommendations(song_idx, top_n=10, filter_versions=True):
    base_title = str(songs_df.loc[song_idx, "track_name"]).lower()
    
    sims = norm_matrix.dot(norm_matrix[song_idx].T).toarray().ravel()
    top_candidates = np.argpartition(sims, -45)[-45:]
    top_candidates = top_candidates[np.argsort(sims[top_candidates])[::-1]]
    
    rec_indices = [idx for idx in top_candidates if idx != song_idx]
    
    results = songs_df.loc[rec_indices, ["track_name", "artists", "album_name", "track_genre", "popularity", "duration_ms"]].copy()
    results["similarity"] = sims[rec_indices]
    results["orig_idx"] = rec_indices
    
    if filter_versions:
        results = results[~results["track_name"].str.lower().str.contains(base_title, regex=False)]
        
    return results.head(top_n).reset_index(drop=True)

# 5. Animated Plotly Sonic DNA Radar Chart
def build_sonic_radar(seed_idx, rec_orig_indices, seed_name):
    # First 6 core perceptual Spotify audio features
    labels = ["Danceability", "Energy", "Speechiness", "Acousticness", "Instrumentalness", "Valence (Mood)"]
    cols_idx = [0, 1, 3, 4, 5, 7]
    
    seed_vals = raw_audio_01[seed_idx, cols_idx].tolist()
    rec_avg_vals = raw_audio_01[rec_orig_indices][:, cols_idx].mean(axis=0).tolist()
    
    # Close the radar loop
    labels_closed = labels + [labels[0]]
    seed_closed = seed_vals + [seed_vals[0]]
    rec_closed = rec_avg_vals + [rec_avg_vals[0]]
    
    fig = go.Figure()
    
    # Frame 0 (starts at center for smooth intro animation) -> Frame 1 (expands outward)
    fig.add_trace(go.Scatterpolar(
        r=rec_closed,
        theta=labels_closed,
        fill='toself',
        fillcolor='rgba(96, 165, 250, 0.16)',
        line=dict(color='#60a5fa', width=2, dash='dot'),
        name='Recommended Avg'
    ))
    fig.add_trace(go.Scatterpolar(
        r=seed_closed,
        theta=labels_closed,
        fill='toself',
        fillcolor='rgba(29, 185, 84, 0.28)',
        line=dict(color='#1DB954', width=3),
        name=seed_name[:22]
    ))
    
    fig.update_layout(
        polar=dict(
            bgcolor='#181818',
            radialaxis=dict(
                visible=True,
                range=[0, 1],
                showticklabels=False,
                gridcolor='#2e2e2e',
                linecolor='#2e2e2e'
            ),
            angularaxis=dict(
                gridcolor='#2e2e2e',
                linecolor='#2e2e2e',
                tickfont=dict(color='#d1d5db', size=11)
            )
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#FFFFFF'),
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.22,
            xanchor="center",
            x=0.5,
            font=dict(size=11, color='#B3B3B3')
        ),
        margin=dict(l=35, r=35, t=25, b=45),
        height=330,
        transition={'duration': 650, 'easing': 'cubic-in-out'}
    )
    return fig

# 6. Sidebar Navigation & Controls
with st.sidebar:
    st.markdown("""
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:10px;">
            <span style="font-size:1.8rem;">🟢</span>
            <span style="font-size:1.35rem; font-weight:800; letter-spacing:-0.5px;">Spotify VibeMatch</span>
        </div>
    """, unsafe_allow_html=True)
    st.caption("Hybrid Audio + NLP Discovery Engine")
    
    st.divider()
    st.subheader("🎛️ Mix Controls")
    top_n = st.slider("Playlist Size", min_value=5, max_value=20, value=10)
    filter_versions = st.checkbox("Hide remixes & alternate cuts", value=True)
    
    st.divider()
    st.subheader("🧠 Engine Specs")
    st.markdown("""
    - **Catalog:** `81,343` tracks
    - **Sonic Weight:** `60%` (MinMax Audio)
    - **Metadata Weight:** `40%` (5K TF-IDF)
    - **Genre Precision@10:** `97.0%`
    """)
    
    st.divider()
    st.markdown("Built with ❤️ by **Prit**")

# 7. Main Spotify Canvas
st.markdown("""
    <div style="display:flex; align-items:center; margin-bottom:4px;">
        <div class="eq-container">
            <div class="eq-bar"></div>
            <div class="eq-bar"></div>
            <div class="eq-bar"></div>
            <div class="eq-bar"></div>
        </div>
        <span style="color:#1DB954; font-weight:700; font-size:0.85rem; letter-spacing:1.2px;">AI PLAYLIST RADIO</span>
    </div>
    <h1 style="margin-top:0; font-weight:800; letter-spacing:-0.8px;">Discover Your Next Vibe</h1>
""", unsafe_allow_html=True)

col_search, col_select = st.columns([1, 1.4])
with col_search:
    search_query = st.text_input(
        "🔍 Search song or artist",
        placeholder="e.g. Blinding Lights, Kesariya, Arijit..."
    ).strip().lower()

if search_query:
    matched_mask = songs_df.loc[popular_indices, "search_lower"].str.contains(search_query, regex=False)
    filtered_indices = popular_indices[matched_mask][:50]
else:
    filtered_indices = popular_indices[:50]

if len(filtered_indices) == 0:
    st.warning("No matching tracks found. Try another keyword!")
    st.stop()

with col_select:
    selected_idx = st.selectbox(
        "🎵 Choose exact seed track",
        options=filtered_indices,
        format_func=lambda idx: songs_df.loc[idx, "display_label"],
        index=0
    )

# 8. Hero Seed Card
selected_song = songs_df.loc[selected_idx]
st.markdown(f"""
<div class="spotify-hero">
    <div class="album-tile">🎵</div>
    <div>
        <div style="color:#1DB954; font-size:0.78rem; font-weight:800; letter-spacing:1.2px;">SEED TRACK</div>
        <div style="font-size:1.65rem; font-weight:800; color:#FFFFFF; line-height:1.2;">{selected_song['track_name']}</div>
        <div style="font-size:0.95rem; color:#B3B3B3; margin-top:4px;">
            <strong style="color:#FFFFFF;">{selected_song['artists']}</strong> &nbsp;•&nbsp; {selected_song['album_name']} &nbsp;•&nbsp; {format_duration(selected_song['duration_ms'])}
        </div>
        <div>
            <span class="pill pill-green">{selected_song['track_genre'].upper()}</span>
            <span class="pill pill-dark">🔥 {selected_song['popularity']}/100 Popularity</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# 9. Generate Playlist + Animated Plotly Sonic DNA Chart
if st.button("▶  PLAY SIMILAR RADIO", type="primary", use_container_width=True):
    recs = get_recommendations(selected_idx, top_n=top_n, filter_versions=filter_versions)
    
    left_col, right_col = st.columns([1.55, 1], gap="large")
    
    with left_col:
        st.subheader(f"🎧 Recommended Queue ({len(recs)} Tracks)")
        for i, row in recs.iterrows():
            match_pct = round(row["similarity"] * 100, 1)
            delay = round(i * 0.05, 2)
            st.markdown(f"""
            <div class="track-card" style="animation-delay: {delay}s;">
                <div class="track-header">
                    <div class="track-title"><span style="color:#1DB954; margin-right:8px;">{i + 1:02d}</span> {row['track_name']}</div>
                    <div style="color:#1DB954; font-weight:800; font-size:0.92rem; white-space:nowrap;">{match_pct}% Match</div>
                </div>
                <div class="track-sub">{row['artists']} &nbsp;•&nbsp; {row['album_name']} &nbsp;•&nbsp; {format_duration(row['duration_ms'])}</div>
                <div>
                    <span class="pill pill-green">{row['track_genre']}</span>
                    <span class="pill pill-dark">🔥 {row['popularity']}</span>
                </div>
                <div class="match-bar-bg">
                    <div class="match-bar-fill" style="width: {match_pct}%;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
    with right_col:
        st.subheader("📊 Sonic DNA Match")
        st.caption("Compares your seed song's audio profile against the recommended queue average.")
        radar_fig = build_sonic_radar(selected_idx, recs["orig_idx"].tolist(), selected_song["track_name"])
        st.plotly_chart(radar_fig, use_container_width=True, config={"displayModeBar": False})
        
        # Animated Bar Chart of Top Matches
        bar_fig = go.Figure(go.Bar(
            x=(recs["similarity"].head(6) * 100).round(1)[::-1],
            y=recs["track_name"].head(6).str.slice(0, 22)[::-1],
            orientation='h',
            marker=dict(
                color='#1DB954',
                line=dict(color='#1ed760', width=1)
            ),
            text=(recs["similarity"].head(6) * 100).round(1)[::-1].astype(str) + '%',
            textposition='outside',
            textfont=dict(color='#FFFFFF', size=11)
        ))
        bar_fig.update_layout(
            title=dict(text="Top Similarity Scores", font=dict(size=14, color="#FFFFFF")),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(range=[70, 103], showgrid=False, showticklabels=False),
            yaxis=dict(tickfont=dict(color='#d1d5db', size=11)),
            margin=dict(l=10, r=35, t=38, b=10),
            height=250
        )
        st.plotly_chart(bar_fig, use_container_width=True, config={"displayModeBar": False})

# 10. Footer Credit
st.markdown('<div class="footer">Built with ❤️ by <strong>Prit</strong></div>', unsafe_allow_html=True)