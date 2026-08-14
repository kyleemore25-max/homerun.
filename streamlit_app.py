import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
# hr_hub.py  –  Daily Home Run Hub style model
import streamlit as st
import requests
import pandas as pd
from datetime import date

st.set_page_config(page_title="Home Run Hub (DIY)", layout="wide", page_icon="⚾")
st.title("⚾ DIY Chef-Style Home Run Hub")
st.caption(f"Updated for {date.today().strftime('%a, %b %d')} • refreshes when you re-run")

# 1. Get today's schedule (MLB Stats API – free, no key)
@st.cache_data(ttl=3600)
def get_schedule(d):
    url = f"https://statsapi.mlb.com/api/v1/schedule?sportId=1&date={d}"
    r = requests.get(url)
    games = []
    for date_entry in r.json().get("dates", []):
        for g in date_entry.get("games", []):
            games.append({
                "gamePk": g["gamePk"],
                "away": g["teams"]["away"]["team"]["name"],
                "home": g["teams"]["home"]["team"]["name"],
                "time": g["gameDate"],
                "venue": g["venue"]["name"]
            })
    return pd.DataFrame(games)

today = date.today().isoformat()
schedule = get_schedule(today)
st.subheader("Today’s Slate")
st.dataframe(schedule, use_container_width=True)

# 2. Placeholder ranking (replace with real Statcast + model)
# In production you would:
# - Pull confirmed lineups via /api/v1/schedule/{gamePk}/lineups
# - Pull Statcast via pybaseball or Baseball Savant CSV
# - Score each batter with the features above
# - Convert score → % with logistic or calibrated XGBoost

st.subheader("Top Home Run Plays (example ranking – wire your model here)")
# Example output structure matching the screenshot
top_picks = [
    {"rank": 1, "player": "Shohei Ohtani", "team": "LAD", "vs": "MIL", "HR_grade": "A+", "HR_%": 31, "signal": "3-SIGNAL • HR DUE"},
    {"rank": 2, "player": "Mike Trout", "team": "LAA", "vs": "KC", "HR_grade": "A+", "HR_%": 28, "signal": "RvR • 2nd"},
    {"rank": 3, "player": "Kyle Schwarber", "team": "PHI", "vs": "MIN*", "HR_grade": "A", "HR_%": 26, "signal": "LvR"},
    # add more after you plug real data
]
st.dataframe(pd.DataFrame(top_picks), use_container_width=True)

st.info("""
**How to make it real & auto-updating**
1. Install: `pip install streamlit requests pandas pybaseball`
2. Add lineup + Statcast pulls (pybaseball.statcast_batter + schedule endpoints)
3. Score every starter → sort by HR probability
4. Deploy free on Streamlit Community Cloud or Hugging Face Spaces → it can re-run on a schedule
5. Optional: add weather (Open-Meteo) and park factors
""")

st.markdown("---")
st.caption("This is a starting skeleton. The original Chef T app uses private simulations + live Statcast. Build on the open-source models linked below for better accuracy.")
