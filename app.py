
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Spotify Podcast Pulse",
    page_icon="🎧",
    layout="wide"
)

df = pd.read_csv("spotify_podcast_cleaned.csv")

st.title("🎧 Spotify Podcast Pulse")
st.subheader("Video-First Discovery and A/B Experiment Analysis")

st.markdown("### Podcast Performance Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Users", len(df))
col2.metric("Total Clicks", int(df["Clicked"].sum()))
col3.metric("Average Listening Time",
            round(df["Listening_Time"].mean(), 2))

st.markdown("### Audio vs Video Analysis")

group_data = df.groupby("Group").agg(
    Clicks=("Clicked", "sum"),
    Listening_Time=("Listening_Time", "mean"),
    Engagement=("Engagement_Score", "mean")
).round(2)

st.dataframe(group_data)

st.markdown("### Engagement Comparison")

fig, ax = plt.subplots()

group_data["Engagement"].plot(
    kind="bar", ax=ax
)

ax.set_ylabel("Engagement Score")
ax.set_xlabel("Recommendation Type")

st.pyplot(fig)

st.markdown("### CTR Analysis")

ctr = df.groupby("Group")["Clicked"].mean() * 100

st.bar_chart(ctr)

st.success("Dashboard Loaded Successfully!")
