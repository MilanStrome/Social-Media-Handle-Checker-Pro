import streamlit as st
import requests
import pandas as pd
import time
import re

st.set_page_config(
    page_title="Handle Checker Pro",
    layout="wide",
    page_icon="🔎"
)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

DEFAULT_PLATFORMS = {
    "Instagram": "https://www.instagram.com/{}/",
    "TikTok": "https://www.tiktok.com/@{}",
    "X": "https://twitter.com/{}",
    "YouTube": "https://www.youtube.com/@{}",
    "Facebook": "https://www.facebook.com/{}",
    "Pinterest": "https://www.pinterest.com/{}",
    "GIPHY": "https://www.giphy.com/{}",
    "Tenor": "https://www.tenor.com/official/{}",
    "Threads": "https://www.threads.net/@{}",
    "Telegram": "https://t.me/{}",
    "Snapchat": "https://www.snapchat.com/add/{}"
}

# ---------- Functions ----------

def check_url(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code == 404:
            return "✅ Available"

        if response.status_code == 200:
            text = response.text.lower()
            if "page not found" in text or "sorry, this page isn" in text:
                return "✅ Available"
            return "❌ Taken"

        return f"⚠️ Manual Check ({response.status_code})"

    except:
        return "Error"

def extract_username_from_url(url):
    parts = url.rstrip("/").split("/")
    return parts[-1].replace("@", "")

# ---------- UI ----------

st.title("🔎 Social Media Handle Checker Pro")
# st.markdown("Premium Internal Tool")

mode = st.radio("Choose Input Mode", ["Username + Platforms", "Paste Full URL"])

results = []

if mode == "Username + Platforms":

    username = st.text_input("Enter Username (ex: pudgypenguins)")

    selected_platforms = st.multiselect(
        "Select Platforms",
        list(DEFAULT_PLATFORMS.keys()),
        default=list(DEFAULT_PLATFORMS.keys())
    )

    if st.button("Check Availability"):

        if username:

            progress = st.progress(0)
            total = len(selected_platforms)

            for i, platform in enumerate(selected_platforms):

                url = DEFAULT_PLATFORMS[platform].format(username)
                status = check_url(url)

                results.append({
                    "Platform": platform,
                    "URL": url,
                    "Status": status
                })

                time.sleep(2)  # Prevent blocking
                progress.progress((i + 1) / total)

            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True)

elif mode == "Paste Full URL":

    full_url = st.text_input("Paste Profile URL")

    if st.button("Check URL"):
        if full_url:
            status = check_url(full_url)
            username = extract_username_from_url(full_url)

            df = pd.DataFrame([{
                "Platform URL": full_url,
                "Username": username,
                "Status": status
            }])

            st.dataframe(df, use_container_width=True)

# # ---------- Custom Platform Section ----------
#
# st.markdown("---")
# st.subheader("➕ Add Custom Platform")
#
# new_platform = st.text_input("Platform Name")
# new_pattern = st.text_input("URL Pattern (use {} for username)")
#
# if st.button("Add Platform"):
#     if new_platform and new_pattern:
#         DEFAULT_PLATFORMS[new_platform] = new_pattern
#         st.success(f"{new_platform} added successfully!")
#

# ------------------------------------------------------------
# Footer
# ------------------------------------------------------------
st.text("")
st.text("")
st.text("")
st.markdown("---")
st.markdown("**✶ Built like a weapon, use like a tool. ✶**")
st.text("- by Ex-Code Warrior Ⓜ")
st.markdown("---")
