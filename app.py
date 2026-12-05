import streamlit as st
import os

st.set_page_config(page_title="Birthday Surprises ❤️", page_icon="🎂",
                   layout="centered", initial_sidebar_state="collapsed")

SISTER_NAME = "AFRA"
NEPHEW_NAME = "HASSAAN"
NEPHEW_AGE = 6
YOUR_NAME = "Your Loving Sister & Aunt"

SISTER_MESSAGE = """My dearest Afra,

Happy Birthday to one of the most special people in my life! ❤️

You deserve all the happiness, love and beautiful things this world has to offer.
May every new day bring you reasons to smile, dream bigger and shine brighter.

Thank you for being a beautiful part of my life. No matter what happens, you will
always have a special place in my heart.

Keep smiling, keep shining and stay blessed. I love you endlessly! 🌸"""

NEPHEW_MESSAGE = """My little HASSAAN! 💙

HAPPY 6TH BIRTHDAY, SUPERSTAR!

Six years of smiles, laughter, mischief and so much happiness!
May your life always be filled with exciting adventures, amazing dreams,
wonderful friends and endless chocolates!

Never stop being curious, brave and wonderful.
Your aunt loves you to the moon and back! 🚀"""

import os

AFRA_PHOTOS = [
    "images/afra1.jpg",
    "images/afra2.jpg",
    "images/afra3.jpg"
]

HASSAAN_PHOTOS = [
    "images/hassaan1.jpg",
    "images/hassaan2.jpg",
    "images/hassaan3.jpg"
]

st.markdown("""
<style>
/* Make all text readable */
.stApp {
    color: #333333 !important;
}

.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp div {
    color: #333333;
}

/* Headings */
h1, h2, h3, h4, h5, h6 {
    color: #29213D !important;
}

/* Buttons */
.stButton button {
    color: #333333 !important;
}

/* Captions */
.stCaption, small {
    color: #555555 !important;
}
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap');
* {font-family:'Poppins',sans-serif}
#MainMenu,footer,header {visibility:hidden}
.stApp {background:linear-gradient(135deg,#fff5f9,#f2efff)}
.block-container {max-width:760px;padding:1.5rem 1rem 3rem}
.hero{text-align:center;padding:24px 8px}
.hero h1{font-family:'Playfair Display',serif;font-size:clamp(38px,9vw,64px);line-height:1.15}
.card{background:rgba(255,255,255,.82);border:1px solid white;border-radius:24px;padding:22px 18px;margin:14px 0;text-align:center;box-shadow:0 10px 30px #8e6d8b18}
.card h2{font-family:'Playfair Display',serif}
.pink{color:#bd477c}.blue{color:#5369c9}
.cake{font-size:76px;text-align:center;animation:bounce 2s infinite}
@keyframes bounce{50%{transform:translateY(-12px)}}
.float{text-align:center;font-size:32px;letter-spacing:7px}
.stButton>button{width:100%;min-height:48px;border:0;border-radius:28px;color:white;background:linear-gradient(90deg,#df639b,#8b75dc);font-weight:600}
.stButton>button:hover{color:white;transform:scale(1.01)}
[data-testid="stImage"] img{border-radius:16px}
.small{text-align:center;color:#967e9b;font-size:12px;padding:20px}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "home"

def go(page):
    st.session_state.page = page

def gallery(files, title, color):
    st.markdown(
        f"<h2 style='text-align:center;color:{color};font-family:Playfair Display'>{title}</h2>",
        unsafe_allow_html=True
    )

    photos = []

    for photo in files:
        if os.path.exists(photo):
            photos.append(photo)
        else:
            st.warning(f"Image not found: {photo}")

    if not photos:
        st.info("No photographs found.")
        return

    cols = st.columns(2)

    for i, photo in enumerate(photos):
        with cols[i % 2]:
            st.image(photo, use_container_width=True)

def footer():
    st.markdown("<hr><p class='small'>Made with endless love ❤️</p>", unsafe_allow_html=True)

if st.session_state.page == "home":
    st.markdown("""
    <div class="hero">
      <div style="font-size:48px">💖</div>
      <h1 class="pink">A Little Box of Happiness</h1>
      <p style="color:#87617e">Two beautiful souls. Two special birthdays. One celebration made with love.</p>
      <div class="float">🎈 ✨ 🎂 ✨ 🎈</div>
    </div>
    <div class="card">
      <div class="cake">🎂</div>
      <h2 class="pink">Welcome to Your Birthday Surprise!</h2>
      <p>Choose your surprise and let the celebration begin!</p>
    </div>""", unsafe_allow_html=True)
    a,b = st.columns(2)
    with a:
        st.markdown("<div class='card'><div style='font-size:55px'>🌸</div><h2 class='pink'>AFRA</h2><p>A dreamy surprise filled with love, flowers and memories.</p></div>", unsafe_allow_html=True)
        if st.button("Open Afra's Surprise 💗"):
            go("afra"); st.rerun()
    with b:
        st.markdown("<div class='card'><div style='font-size:55px'>🚀</div><h2 class='blue'>HASSAAN</h2><p>A magical adventure for our six-year-old superstar!</p></div>", unsafe_allow_html=True)
        if st.button("Open Hassaan's Surprise 💙"):
            go("hassaan"); st.rerun()
    footer()

elif st.session_state.page == "afra":
    st.markdown("""
    <div class="hero">
      <div style="font-size:48px">🌸</div><h1 class="pink">Happy Birthday!</h1>
      <h2 class="pink">AFRA ❤️</h2><p style="color:#94647f">Today, the world celebrates someone beautiful.</p>
      <div class="float">🌷 💗 ✨ 🌸 💕</div>
    </div>
    <div class="card"><div class="cake">🎂</div><h2 class="pink">Make a Beautiful Wish!</h2>
    <p>May all your wishes come true. May your heart always be happy and your days beautiful.</p>
    <div style="font-size:30px">🕯️ ✨ 🕯️ ✨ 🕯️</div></div>
    """, unsafe_allow_html=True)
    if st.button("Send Me Birthday Magic ✨"):
        st.balloons(); st.success("A little extra birthday magic for you, Afra! 💗")
    st.markdown("<div class='card'><h2 class='pink'>A Letter Just For You 💌</h2></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><p style='white-space:pre-line;color:#765269'>{SISTER_MESSAGE}</p></div>", unsafe_allow_html=True)
    gallery(AFRA_PHOTOS, "Our Precious Memories 📸", "#bd477c")
    st.markdown("<div class='card'><h2 class='pink'>Forever Special 🌹</h2><p>You make life more beautiful simply by being in it.</p><h3 class='pink'>Love You Always! ❤️</h3></div>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center;color:#bd477c'>With love, {YOUR_NAME}</p>", unsafe_allow_html=True)
    if st.button("⬅ Back to Birthday Home"):
        go("home"); st.rerun()
    footer()

elif st.session_state.page == "hassaan":
    st.markdown(f"""
    <div class="hero">
      <div style="font-size:48px">💙</div><h1 class="blue">HAPPY BIRTHDAY!</h1>
      <h2 class="blue">HASSAAN 🥳</h2><h2 class="blue">LEVEL {NEPHEW_AGE} UNLOCKED!</h2>
      <p style="color:#6376a5">Our little superstar is turning SIX!</p>
      <div class="float">🚀 ⭐ 🎮 🎈 🦸</div>
    </div>
    <div class="card"><div class="cake">🎂</div><h2 class="blue">It's Your Big Day, Champ!</h2>
    <p>Six years of happiness, fun and adventures! Get ready for cake, gifts and surprises!</p>
    <div style="font-size:36px">🎁 🎉 🧸 🚀 ⭐</div></div>
    """, unsafe_allow_html=True)
    if st.button("🚀 LAUNCH THE BIRTHDAY PARTY!"):
        st.balloons(); st.snow(); st.success("MISSION SUCCESSFUL! Happy 6th Birthday, HASSAAN! 🎉")
    st.markdown("<div class='card'><h2 class='blue'>🏆 Your Birthday Superpowers</h2><p>⭐ Super Smile<br>🚀 Super Imagination<br>🦸 Super Courage<br>💙 Super Kindness<br>🎮 Super Fun</p><h2 class='blue'>You Are Our Little Champion!</h2></div>", unsafe_allow_html=True)
    st.markdown("<div class='card'><h2 class='blue'>A Special Message For You 💌</h2></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><p style='white-space:pre-line;color:#52638c'>{NEPHEW_MESSAGE}</p></div>", unsafe_allow_html=True)
    gallery(HASSAAN_PHOTOS, "My Little Superstar's Memories 📸", "#5369c9")
    st.markdown("<div class='card'><h2 class='blue'>To The Moon And Back 🌙</h2><p>Keep dreaming big, little champ. The world is full of adventures waiting for you!</p><h2 class='blue'>Lots of Love! 💙</h2></div>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center;color:#5369c9'>From your favourite aunt, {YOUR_NAME}</p>", unsafe_allow_html=True)
    if st.button("⬅ Back to Birthday Home"):
        go("home"); st.rerun()
    footer()
