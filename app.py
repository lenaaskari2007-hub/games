import streamlit as st
import random


def show_hands():
    # st.markdown("user choice:\n")
    st.markdown(f"you chose '{user_choice}'")
    st.markdown("\n")
    # st.markdown("computer choice:\n")
    st.markdown(f"computer chose '{computer_choice}'")
    st.markdown("\n")


with st.container(border=True, key="Title_container", gap="small"):
    st.title("Rock Paper Scissors")
    st.markdown("Welcome to Rock, Paper, Scissors!  \n Choose your move and see if you can beat the computer!")
# define buttons
# st.button("Rock", key="Rock_button", type="secondary")
# st.button("Paper", key="Paper_button", type="secondary")
# st.button("Scissors", key="Scissors_button")
    options = ["Rock", "Paper", "Scissors"]
    user_choice = None
    # print choices
    space1, rock, paper, scissors, space2 = st.columns(5)
    with rock:
        if st.button("Rock", key="Rock_button"):
            user_choice = options[0]
        # st.markdown("you chose Rock! ")
        # st.markdown(f"computer chose {computer_choice}")
    with paper:
        if st.button("Paper", key="Paper_button"):
            user_choice = options[1]
        # st.markdown("you chose Paper! ")
        # st.markdown(f"computer chose {computer_choice}")
    with scissors:
        if st.button("Scissors", key="Scissors_button"):
            user_choice = options[2]
        # st.markdown("you chose Scissors! ")
        # st.markdown(f"computer chose {computer_choice}")
    if "win_count" not in st.session_state:
        st.session_state.win_count = 0
    if "lose_count" not in st.session_state:
        st.session_state.lose_count = 0
    if "tie_count" not in st.session_state:
        st.session_state.tie_count = 0
    if "turns" not in st.session_state:
        st.session_state.turns = 0
    if user_choice is not None:
        computer_choice = random.choice(options)
        st.session_state.turns += 1
        st.markdown(f"Turn : {st.session_state.turns}")
        # tie
        if user_choice == computer_choice:
            show_hands()
            st.markdown("tie")
            st.session_state.tie_count += 1
        # lose
        elif user_choice == "Rock" and computer_choice == "Paper":
            show_hands()
            st.markdown("you lose")
            st.session_state.lose_count += 1
        elif user_choice == "Paper" and computer_choice == "Scissors":
            show_hands()
            st.markdown("you lose")
            st.session_state.lose_count += 1
        elif user_choice == "Scissors" and computer_choice == "Rock":
            show_hands()
            st.markdown("you lose")
            st.session_state.lose_count += 1
        # win
        elif user_choice == "Paper" and computer_choice == "Rock":
            show_hands()
            st.markdown("you win")
            st.session_state.win_count += 1
        elif user_choice == "Scissors" and computer_choice == "Paper":
            show_hands()
            st.markdown("you win")
            st.session_state.win_count += 1
        elif user_choice == "Rock" and computer_choice == "Scissors":
            show_hands()
            st.markdown("you win")
            st.session_state.win_count += 1

    space1, tie, win, lose, space2 = st.columns(5)
    with win:
        st.metric("Wins count ", st.session_state.win_count)
    with lose:
        st.metric("lose count ", st.session_state.lose_count)
    with tie:
        st.metric("tie count ", st.session_state.tie_count)


st.markdown("""
<style>

/* PAGE */
.stApp {
    background: linear-gradient(
        120deg,
        #B9D7FF 0%,
        #DCC8FF 48%,
        #FFC5E5 100%
    );
}

/* GAME CARD */
.st-key-Title_container {
    max-width: 850px;
    margin: 35px auto;
    padding: 35px 40px;
    background: rgba(255, 255, 255, 0.72);
    backdrop-filter: blur(25px);
    -webkit-backdrop-filter: blur(25px);
    border: 2px solid rgba(255,255,255,0.9);
    border-radius: 32px;
    box-shadow: 0 20px 55px rgba(100,70,160,0.16);
}

/* TITLE */
.st-key-Title_container h1 {
    text-align: center;
    color: #59358F;
    font-size: 40px;
    font-weight: 850;
    margin-bottom: 12px;
}

/* TEXT */
.st-key-Title_container p {
    color: #74618F;
    font-size: 16px;
    line-height: 1.8;
    text-align: center;
}

/* BUTTONS */
.st-key-Title_container div[data-testid="stButton"] button {
    width: 100%;
    min-height: 85px;
    border-radius: 23px;
    border: 2px solid rgba(255,255,255,0.9);
    background: linear-gradient(145deg, #E9B5FF, #F58DCB);
    color: white !important;
    font-size: 19px;
    font-weight: 800;
    box-shadow: 0 8px 20px rgba(177,110,210,0.22);
    transition: all 0.25s ease;
}

.st-key-Title_container div[data-testid="stButton"] button p {
    color: white !important;
    font-weight: 800;
}

.st-key-Title_container div[data-testid="stButton"] button:hover {
    transform: translateY(-5px);
    background: linear-gradient(145deg, #B994FF, #F16DBB);
    box-shadow: 0 12px 25px rgba(177,90,200,0.3);
    border-color: white;
}

/* ROUND RESULT */
.st-key-Title_container [data-testid="stMarkdownContainer"] {
    color: #62458D;
}

/* SCORE SECTION */
.st-key-Title_container [data-testid="stMetric"] {
    background: rgba(255,255,255,0.82);
    border: 1px solid #E5D2F5;
    border-radius: 22px;
    padding: 18px 12px;
    text-align: center;
    box-shadow: 0 5px 16px rgba(130,90,170,0.08);
}

.st-key-Title_container [data-testid="stMetricLabel"] {
    color: #8663A8;
    font-weight: 700;
    justify-content: center;
}

.st-key-Title_container [data-testid="stMetricValue"] {
    color: #603C98;
    font-size: 32px;
    font-weight: 850;
}

/* DIVIDER */
.st-key-Title_container hr {
    border-color: #E5D2F5;
    margin: 25px 0;
}

/* SMALL SCREEN */
@media (max-width: 640px) {
    .st-key-Title_container {
        padding: 20px 14px;
    }

    .st-key-Title_container h1 {
        font-size: 29px;
    }
}

</style>
""", unsafe_allow_html=True)
