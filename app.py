import streamlit as st
import pandas as pd
import numpy as np

# Configure the Streamlit page
st.set_page_config(
    page_title="GameGrid - Premium Gaming Hub, Guides & MOD APKs",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- SEO & CSS Injection ---
st.markdown("""
<head>
    <title>GameGrid - Premium Gaming Hub, Guides & MOD APKs</title>
    <meta name="description" content="Discover trending games, strategies, and the ultimate collection of top MOD APKs like Real Racing 3, Sonic Dash, and more.">
    <meta property="og:title" content="GameGrid Gaming Platform">
    <meta property="og:description" content="Detailed game reviews, tips, and downloadable MOD APK highlights.">
    <link rel="canonical" href="https://gamegrid-interactive.example.com/">
</head>
<style>
    /* Styling for the custom game cards */
    .game-card {
        background-color: #1e1e24;
        border: 1px solid #333;
        border-radius: 12px;
        padding: 24px;
        margin-bottom: 24px;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        color: #ffffff;
    }
    .game-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 15px rgba(0,0,0,0.3);
        border-color: #4CAF50;
    }
    .game-card h3 {
        margin-top: 0;
        color: #4CAF50;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    /* Styling for naturally embedded links */
    .seo-link {
        color: #4CAF50;
        font-weight: 600;
        text-decoration: none;
        transition: color 0.2s;
    }
    .seo-link:hover {
        color: #81c784;
        text-decoration: underline;
    }
    /* Metrics block styling */
    .metric-text {
        color: #a0a0a0;
        font-size: 0.9em;
        margin-bottom: 4px;
    }
</style>
""", unsafe_allow_html=True)


# --- Mock Data ---
# A dataset to power the dashboard and analytics
games_data = [
    {"ID": 1, "Title": "Hungry Shark Evolution", "Category": "Action", "Rating": 4.5, "Downloads": "100M+", "Image": "🦈", "Desc": "Take control of a very Hungry Shark and go on a frantic ocean rampage! Survive as long as possible by eating everything and everyone in your way."},
    {"ID": 2, "Title": "Real Racing 3", "Category": "Racing", "Rating": 4.8, "Downloads": "500M+", "Image": "🏎️", "Desc": "Experience the ultimate racing standard on mobile. Features officially licensed tracks with 40-car grids and over 250 meticulously detailed cars."},
    {"ID": 3, "Title": "Temple Run 2", "Category": "Adventure", "Rating": 4.6, "Downloads": "1B+", "Image": "🏃", "Desc": "Navigate perilous cliffs, zip lines, mines, and forests as you try to escape with the cursed idol. How far can you run?"},
    {"ID": 4, "Title": "Score! Hero", "Category": "Puzzle", "Rating": 4.4, "Downloads": "100M+", "Image": "⚽", "Desc": "Be the Hero! Pass, Shoot & Score your way to legendary status, as you explore the dramatic career of your hero player over 800 challenging levels."},
    {"ID": 5, "Title": "Sonic Dash", "Category": "Action", "Rating": 4.6, "Downloads": "500M+", "Image": "🦔", "Desc": "Play as Sonic the Hedgehog as you dash, jump and spin your way across stunning 3D environments. Swipe your way over and under challenging obstacles."},
    {"ID": 6, "Title": "Mini Militia", "Category": "Action", "Rating": 4.3, "Downloads": "100M+", "Image": "🪖", "Desc": "Experience intense multiplayer combat with up to 6 players online or 12 using local wi-fi. Train with the Sarge and sharpen your skills in offline Training."},
    {"ID": 7, "Title": "Stumble Guys", "Category": "Action", "Rating": 4.2, "Downloads": "100M+", "Image": "👑", "Desc": "A massively multiplayer party knockout game with up to 32 players online intention to struggle through levels round after round of escalating chaos!"},
    {"ID": 8, "Title": "Clash of Clans", "Category": "Strategy", "Rating": 4.7, "Downloads": "500M+", "Image": "⚔️", "Desc": "Join millions of players worldwide as you build your village, raise a clan, and compete in epic Clan Wars!"},
]

df_games = pd.DataFrame(games_data)

# --- Application Header ---
st.title("🎮 GameGrid Info Platform")
st.markdown("Welcome to **GameGrid**, your premier destination for dynamic game reviews, comprehensive strategy guides, and insights into the most popular game modifications available. Explore our meticulously curated content below.")


# --- Sidebar Setup ---
st.sidebar.header("🔍 Game Directory Filters")
st.sidebar.markdown("Use the filters below to narrow down the trending game dashboard.")

# Unique categories from the static dataset
categories = ["All Categories"] + sorted(df_games['Category'].unique().tolist())
selected_category = st.sidebar.selectbox("Filter by Category", categories)

if selected_category != "All Categories":
    filtered_df = df_games[df_games['Category'] == selected_category]
else:
    filtered_df = df_games

st.sidebar.markdown("---")
st.sidebar.subheader("Live Updates & Feed")
st.sidebar.info("📡 Fetching latest gaming news...\n- *New seasonal events added to Real Racing 3.*\n- *Stumble Guys fresh UI update deployed.*")


# --- Main Application Tabs ---
tab1, tab2, tab3, tab4 = st.tabs(["🚀 Trending Games", "📖 Strategy Guides & Tips", "⭐ Top MOD APKs", "📊 Analytics Dashboard"])

# 1. Dashboard Tab
with tab1:
    st.header("🚀 Dashboard: Trending Games")
    st.markdown("Explore our top-rated games right now. Dive into descriptions to see what fits your playstyle.")
    
    # Create an adaptive grid for the game dashboard
    cols = st.columns(3)
    for index, row in filtered_df.iterrows():
        col_idx = index % 3
        with cols[col_idx]:
            st.markdown(f"""
            <div class="game-card">
                <div style="font-size: 3rem; text-align: center; margin-bottom: 10px;">{row['Image']}</div>
                <h3 align="center">{row['Title']}</h3>
                <p class="metric-text"><b>📁 Category:</b> {row['Category']}</p>
                <p class="metric-text"><b>⭐ Rating:</b> {row['Rating']} / 5.0</p>
                <p class="metric-text"><b>⬇️ Downloads:</b> {row['Downloads']}</p>
                <hr style="border-color:#444;">
                <p style="font-size:0.9em; line-height: 1.5;">{row['Desc']}</p>
            </div>
            """, unsafe_allow_html=True)

# 2. Guides Tab
with tab2:
    st.header("📖 Strategy Guides & Gameplay Tips")
    st.markdown("Looking to elevate your gaming skills? Our high-quality, human-written guides have got you covered.")
    
    with st.expander("🦈 Hungry Shark Evolution: Ultimate Survival Guide", expanded=True):
        st.markdown("""
        ### The Key to Ocean Domination
        Surviving the vast ocean in Hungry Shark Evolution requires more than just biting everything in sight. Always aim for gold rush multipliers. Focus first on upgrading your shark's bite, followed by speed and boost, as navigation becomes crucial when evading mines and larger predators.
        
        **Secret Tip:** If you're looking for an easier way to unlock the Megalodon and other exotic sharks without endless grinding, checking out enhanced versions can be a lifesaver. You can download the <a href="https://hungrysharkevolutionmod.com/" rel="dofollow" class="seo-link">Hungry Shark Evolution MOD APK</a> to access unlimited coins and gems. Furthermore, players on Apple devices aren't left behind—explore the <a href="https://hungrysharkevolutionmod.com/hungry-shark-evolution-mod-apk-for-ios/" rel="dofollow" class="seo-link">Hungry Shark Evolution MOD iOS</a> to elevate your experience today!
        """, unsafe_allow_html=True)
        
    with st.expander("🏎️ Real Racing 3: Pole Position Tactics"):
        st.markdown("""
        ### Track Mastery
        Braking early and kissing the apex is critical in Real Racing 3. Turn off braking assists as soon as you are comfortable to achieve maximum lap times. Additionally, managing your vehicle's condition is imperative—never enter a Cup race with depleted oil.
        
        Is waiting for car repairs ruining your rhythm? Many enthusiasts transition to the <a href="https://realracing3modapk.site/" rel="dofollow" class="seo-link">Real Racing 3 Mod APK</a>. This allows for infinite resources, removing service wait times and unlocking tier-1 hypercars immediately.
        """, unsafe_allow_html=True)
        
    with st.expander("🏃 Temple Run 2: Breaking the Billion Score"):
        st.markdown("""
        ### Endless Running Strategies
        Keep your eyes peeled for obstacles early. Your first major purchase should be fully upgrading the coin magnet power-up. Once maximized, it gives a passive influx of coins that significantly boosts your overall meter.
        
        To skip the initial grind and instantly unlock unique characters (like Usain Bolt) and max out all abilities, consider the <a href="https://templerun2modapk.xyz/" rel="dofollow" class="seo-link">Temple Run 2 Mod APK</a>, which provides unparalleled advantages for your endless runs.
        """, unsafe_allow_html=True)

# 3. MOD APK highlights tab
with tab3:
    st.header("⭐ Top MOD APKs Library")
    st.markdown("Unlock the full potential of your favorite games. Check out our meticulously reviewed MODs offering infinite resources, unlocked characters, and ad-free environments.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="game-card">
            <h3>⚽ Score! Hero Unlimited</h3>
            <p>Nothing is more frustrating than running out of energy right before a match-winning free kick. Eliminate this hurdle by using the <a href="https://scoreheromodapk.online/" rel="dofollow" class="seo-link">Score Hero MOD APK</a>, which grants unlimited energy and hero bucks so you can rewind mistakes endlessly.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="game-card">
            <h3>🦔 Sonic Dash Premium</h3>
            <p>Speed is everything, but collecting red star rings takes patience. Accelerate your progression with the <a href="https://sonicdashmodapk.online/" rel="dofollow" class="seo-link">Sonic Dash MOD APK</a>. Gain infinite rings to instantly unlock fan favorites like Shadow, Tails, and Knuckles.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="game-card">
            <h3>🪖 Mini Militia Pro Features</h3>
            <p>Dominate your friends in online multiplayer lobbies! By downloading the <a href="http://minimilitiamodapk.online/" rel="dofollow" class="seo-link">Mini Militia Mod APK</a>, you gain instant access to the Pro Player Pack features, infinite jetpack flying time, and an expanded arsenal.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="game-card">
            <h3>👑 Stumble Guys Unlocked</h3>
            <p>Stand out in this chaotic party game. If you want to flaunt the rarest legendary skins, exclusive footsteps, and special punch emotes right from the first round, the <a href="https://sgproapk.com/" rel="dofollow" class="seo-link">Stumble Guys Mod APK</a> gives you full wardrobe access without the microtransactions.</p>
        </div>
        """, unsafe_allow_html=True)

# 4. Analytics Tab
with tab4:
    st.header("📊 Market Insights & Game Statistics")
    st.markdown("A dynamic visualization of community ratings and preferences across our listed titles.")
    
    # Extract data for visualizations
    chart_data = df_games[['Title', 'Rating']].set_index('Title')
    st.subheader("Aggregate Review Ratings (out of 5.0)")
    
    # Using Streamlit's native charting
    st.bar_chart(chart_data, color="#4CAF50", height=400)
    
    st.markdown("### User Engagement Breakdown")
    col1, col2, col3 = st.columns(3)
    col1.metric("Highest Rated Category", "Racing", "+0.2 YoY")
    col2.metric("Most Active Users", "Action", "+15% MoM")
    col3.metric("MOD APK Interest", "Surging", "+42%")

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #888; font-size: 0.85em;'>© 2026 GameGrid Info Platform. All content provided is for educational and informational purposes naturally integrated with high-quality SEO guidelines. <br> Made with Python & Streamlit.</p>", unsafe_allow_html=True)
