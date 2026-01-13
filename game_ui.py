import streamlit as st
import random

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Guess Comp V/s Golu",
    page_icon="🎯",
    layout="centered"
)

st.title("🎯 Guess Comp V/s Golu's")
st.caption("An Advanced Number Guessing Game")

# ---------- SIDEBAR ----------
st.sidebar.header("🎮 Game Settings")

difficulty = st.sidebar.selectbox(
    "Choose Difficulty",
    ["Easy", "Medium", "Hard"]
)

if difficulty == "Easy":
    max_number = 50
    lives = 10
elif difficulty == "Medium":
    max_number = 100
    lives = 7
else:
    max_number = 200
    lives = 5

# ---------- SESSION STATE ----------
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, max_number)
    st.session_state.attempts = 0
    st.session_state.lives = lives
    st.session_state.game_over = False
    st.session_state.last_diff = None

# Reset if difficulty changes
if st.session_state.last_diff != difficulty:
    st.session_state.number = random.randint(1, max_number)
    st.session_state.attempts = 0
    st.session_state.lives = lives
    st.session_state.game_over = False
    st.session_state.last_diff = difficulty

# ---------- MAIN GAME ----------
st.write(f"🔢 Guess a number between **1 and {max_number}**")

guess = st.number_input(
    "Enter your guess",
    min_value=1,
    max_value=max_number,
    step=1
)

if st.button("🎯 Guess"):
    if not st.session_state.game_over:
        st.session_state.attempts += 1
        st.session_state.lives -= 1

        diff = abs(guess - st.session_state.number)

        if guess == st.session_state.number:
            score = (st.session_state.lives + 1) * 10
            st.success(
                f"🏆 Golu Wins!\n\n"
                f"Attempts: {st.session_state.attempts}\n"
                f"Score: {score}"
            )
            st.balloons()
            st.session_state.game_over = True

        else:
            if diff <= 3:
                st.warning("🔥 Very Hot!")
            elif diff <= 10:
                st.info("🌡️ Warm")
            else:
                st.error("❄️ Cold")

            if guess < st.session_state.number:
                st.write("⬇️ Try Higher")
            else:
                st.write("⬆️ Try Lower")

            if st.session_state.lives == 0:
                st.session_state.game_over = True
                st.error(
                    f"💀 Game Over!\n\n"
                    f"The number was **{st.session_state.number}**"
                )

    else:
        st.info("Game finished. Please reset to play again.")

# ---------- STATUS PANEL ----------
st.divider()
col1, col2, col3 = st.columns(3)

col1.metric("🔁 Attempts", st.session_state.attempts)
col2.metric("❤️ Lives Left", st.session_state.lives)
col3.metric("🎯 Difficulty", difficulty)

# ---------- RESET ----------
if st.button("🔄 Reset Game"):
    st.session_state.number = random.randint(1, max_number)
    st.session_state.attempts = 0
    st.session_state.lives = lives
    st.session_state.game_over = False
