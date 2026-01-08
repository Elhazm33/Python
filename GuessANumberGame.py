import streamlit as st
import random

# Page setup with your custom title and icon
st.set_page_config(page_title='Number Guessing Game', page_icon="🔢", layout='centered')

# Background Colour:
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] {background-color: #2F2F2F;}
    .input-label {color: #FFFFFF; font-weight: bold;}
</style>
""", unsafe_allow_html=True)

# Colorful title:
st.markdown("""
<h1 style='text-align: center;'>
    <span style='color: #FF6F91;'>🎯</span>
    <span style='color: #FFB347;'>Guess</span>
    <span style='color: #FFE066;'>The</span>
    <span style='color: #6FFFB0;'>Number</span>
    <span style='color: #6FC2FF;'>Game</span>
    <span style='color: #C996FF;'>🎯</span>
</h1>
""", unsafe_allow_html=True)

# Instructions:
st.markdown("""
<div style='text-align: left;'>
    <span style='font-size:20px; color:#4682B4;'><strong>INSTRUCTIONS:</strong></span><br>
    <span style='font-size:15px; color:#BA55D3;'>
        A) Guess a number between 1 and 20.<br>
        B) You have only 8 attempts.<br>
        C) Only valid numbers allowed!<br><br>
    </span>
</div>
""", unsafe_allow_html=True)

# Initialize session state:
game_data = {
    'number': random.randint(1, 20),   # Random number to guess
    'attempts': 1,                     # Start at attempt 1
    'message': "Enter your guess to start!",  # First message
    'game_over': False,                # Game not over yet
    'user_guess': ""                   # Input box starts empty
}

for key, value in game_data.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Game functions:
def guess_number():
    if st.session_state.game_over: return  # Skip if game over
    
    try: guess = int(st.session_state.user_guess)  # Convert to number
    except: 
        st.session_state.message = "❌ Invalid input! Enter a single number."
        return
    
    # Check the guess:
    if guess == st.session_state.number:
        st.session_state.message = f"✅ Correct! You guessed it in {st.session_state.attempts} attempts!"
        st.session_state.game_over = True
    elif st.session_state.attempts >= 8:
        st.session_state.message = f"💀 Game Over! The number was {st.session_state.number}."
        st.session_state.game_over = True
    elif guess < st.session_state.number:
        st.session_state.message = "⬆️ Try a higher number!"
        st.session_state.attempts += 1
    else:
        st.session_state.message = "⬇️ Try a lower number!"
        st.session_state.attempts += 1

def reset_game():
    st.session_state.number = random.randint(1, 20)
    st.session_state.attempts = 1
    st.session_state.message = "🔄 Game Reset! Enter your guess."
    st.session_state.game_over = False
    st.session_state.user_guess = ""
    st.snow()  # Snow effect on reset

# User input
st.markdown('<div class="input-label">Enter Your Guesses Here ⤵️</div>', unsafe_allow_html=True)
st.text_input("", key="user_guess")

# Buttons in two columns
col1, col2 = st.columns(2)
col1.button("Guess", on_click=guess_number, key="guess")
col2.button("Reset", on_click=reset_game, key="reset")

st.markdown("<div style='margin-top:20px;'></div>", unsafe_allow_html=True)  # Space

# Display game status
msg_col, att_col = st.columns([3, 1])  # Message wide, attempts narrow
msg_col.success(st.session_state.message)
att_col.info(f"Attempts: {st.session_state.attempts}/8")