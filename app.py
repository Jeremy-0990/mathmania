
import streamlit as st
import random
import math
import time
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="Math Mania Ultimate",
    page_icon="🧮",
    layout="wide"
)

# -----------------------
# SESSION STATE
# -----------------------

defaults = {
    "score": 0,
    "coins": 0,
    "level": 1,
    "xp": 0,
    "lives": 3,
    "streak": 0,
    "best_streak": 0,
    "correct": 0,
    "wrong": 0,
    "question": "",
    "answer": None,
    "game_deadline": None,
    "momentum": False,
    "hint": False,
    "overdrive": False,
    "critical": False,
    "lucky": False,
    "revive": False,
    "skip_tickets": 0,
    "player": "",
    "difficulty": "Beginner",
    "last_notice": "",
    "game_started": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def new_game():
    for key, value in defaults.items():
        st.session_state[key] = value


# -----------------------
# QUESTION GENERATOR
# -----------------------

def generate_question(level):

    if level == "Beginner":
        op = random.choice(["+", "-", "*", "/"])

        if op == "+":
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            return f"{a} + {b}", a + b

        elif op == "-":
            a = random.randint(5, 20)
            b = random.randint(1, a)
            return f"{a} - {b}", a - b

        elif op == "*":
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            return f"{a} × {b}", a * b

        else:
            b = random.randint(1, 10)
            ans = random.randint(1, 10)
            return f"{b * ans} ÷ {b}", ans

    elif level == "Medium":
        kind = random.choice(["percent", "multiply", "mixed"])

        if kind == "percent":
            p = random.choice([10, 20, 25, 50])
            n = random.randint(20, 400)
            return f"{p}% of {n}", p * n / 100

        elif kind == "multiply":
            a = random.randint(10, 50)
            b = random.randint(5, 20)
            return f"{a} × {b}", a * b

        else:
            a = random.randint(10, 50)
            b = random.randint(1, 20)
            c = random.randint(1, 10)
            return f"({a} + {b}) × {c}", (a + b) * c

    else:
        kind = random.choice(["power", "sqrt", "algebra"])

        if kind == "power":
            a = random.randint(2, 8)
            b = random.randint(2, 4)
            return f"{a}^{b}", a ** b

        elif kind == "sqrt":
            n = random.choice([4, 9, 16, 25, 36, 49, 64, 81, 100])
            return f"√{n}", int(math.sqrt(n))

        else:
            x = random.randint(1, 20)
            return f"x + 5 = {x + 5}", x


# -----------------------
# SIDEBAR
# -----------------------

st.sidebar.title("🧮 Math Mania Ultimate")

if st.sidebar.button("🔄 New Game", use_container_width=True):
    new_game()
    st.rerun()

player = st.sidebar.text_input(
    "Player Name",
    value=st.session_state.player,
    placeholder="Enter your name..."
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Beginner", "Medium", "Advanced"],
    index=["Beginner", "Medium", "Advanced"].index(
        st.session_state.difficulty
    )
)

st.session_state.player = player
st.session_state.difficulty = difficulty

coin_rewards = {
    "Beginner": 5,
    "Medium": 10,
    "Advanced": 20
}

# Start game and timer once
if player and not st.session_state.game_started:
    st.session_state.game_started = True
    st.session_state.game_deadline = time.time() + 60
    st.session_state.question, st.session_state.answer = (
        generate_question(difficulty)
    )

# -----------------------
# TIMER REFRESH
# -----------------------

if st.session_state.game_started and st.session_state.lives > 0:
    st_autorefresh(interval=1000, key="game_timer_refresh")

    now = time.time()

    if now >= st.session_state.game_deadline:

        st.session_state.lives -= 1
        st.session_state.wrong += 1
        st.session_state.streak = 0
        st.session_state.last_notice = "⏰ TIME'S UP! You lost one life!"

        if st.session_state.lives <= 0 and st.session_state.revive:
            st.session_state.revive = False
            st.session_state.lives = 3
            st.session_state.last_notice = "❤️ REVIVED! You have 3 new lives!"

        if st.session_state.lives > 0:
            st.session_state.game_deadline = time.time() + 60
            st.session_state.question, st.session_state.answer = (
                generate_question(difficulty)
            )
        else:
            st.session_state.game_deadline = None

        st.rerun()

# -----------------------
# SIDEBAR STATS
# -----------------------

st.sidebar.divider()
st.sidebar.header("📊 Player Stats")

st.sidebar.metric("🏆 Score", st.session_state.score)
st.sidebar.metric("🪙 Coins", st.session_state.coins)
st.sidebar.metric("⭐ Level", st.session_state.level)
st.sidebar.metric("❤️ Lives", st.session_state.lives)
st.sidebar.metric("🔥 Streak", st.session_state.streak)
st.sidebar.metric(
    "✨ XP",
    f"{st.session_state.xp}/{st.session_state.level * 100}"
)
st.sidebar.metric("⏭ Skip Tickets", st.session_state.skip_tickets)

# -----------------------
# UPGRADE SHOP
# -----------------------

st.sidebar.divider()
st.sidebar.header("🛒 Upgrade Shop")


def purchase_upgrade(name, price, upgrade):
    if st.session_state.coins >= price:
        st.session_state.coins -= price

        if upgrade == "skip_tickets":
            st.session_state.skip_tickets += 3
        else:
            st.session_state[upgrade] = True

        st.sidebar.success(f"Purchased {name}!")
    else:
        st.sidebar.warning("Not enough coins!")


shop_items = [
    ("⚡ Momentum (50)", "Momentum", 50, "momentum"),
    ("💡 Hint Giver (100)", "Hint Giver", 100, "hint"),
    ("⏭ Skip Tickets (100)", "Skip Tickets", 100, "skip_tickets"),
    ("🚀 Overdrive (200)", "Overdrive", 200, "overdrive"),
    ("💥 Critical Hit (500)", "Critical Hit", 500, "critical"),
    ("🎁 Lucky Chest (600)", "Lucky Chest", 600, "lucky"),
    ("❤️ Revive (1000)", "Revive", 1000, "revive")
]

for button_label, name, price, upgrade in shop_items:
    if st.sidebar.button(button_label, use_container_width=True):
        if upgrade != "skip_tickets" and st.session_state[upgrade]:
            st.sidebar.info("Already owned!")
        else:
            purchase_upgrade(name, price, upgrade)
            st.rerun()

# -----------------------
# GAME OVER
# -----------------------

st.title("🧮 Math Mania Ultimate")

if st.session_state.lives <= 0:

    st.error("💀 GAME OVER")
    st.subheader("🏆 Final Results")

    st.write(f"Player: {player or 'Player'}")
    st.write(f"Final Score: {st.session_state.score}")
    st.write(f"Coins Earned: {st.session_state.coins}")
    st.write(f"Correct Answers: {st.session_state.correct}")
    st.write(f"Wrong Answers: {st.session_state.wrong}")
    st.write(f"Best Streak: {st.session_state.best_streak}")
    st.write(f"Level Reached: {st.session_state.level}")

    if st.button("🔄 Play Again"):
        new_game()
        st.rerun()

    st.stop()

# -----------------------
# MAIN GAME
# -----------------------

if not player:
    st.info("👈 Enter your Player Name in the sidebar to start playing!")
    st.stop()

st.subheader(f"👋 Welcome, {player}!")

if st.session_state.last_notice:
    st.warning(st.session_state.last_notice)
    st.session_state.last_notice = ""

# -----------------------
# LARGE TIMER DISPLAY
# -----------------------

if st.session_state.game_deadline is not None:

    seconds_left = max(
        0,
        math.ceil(st.session_state.game_deadline - time.time())
    )

    minutes = seconds_left // 60
    seconds = seconds_left % 60
    timer_text = f"{minutes:02d}:{seconds:02d}"

    if seconds_left <= 10:
        timer_color = "#ff3333"
        timer_label = "🚨 HURRY UP!"
    elif seconds_left <= 20:
        timer_color = "#ff9900"
        timer_label = "⚠️ TIME IS RUNNING OUT!"
    else:
        timer_color = "#20b26b"
        timer_label = "⏰ TIME REMAINING"

    st.markdown(
        f"""
        <div style="
            background: rgba(128,128,128,0.12);
            border: 3px solid {timer_color};
            border-radius: 18px;
            padding: 18px;
            text-align: center;
            margin: 15px 0 25px 0;
        ">
            <div style="
                font-size: 20px;
                font-weight: bold;
                color: {timer_color};
            ">{timer_label}</div>
            <div style="
                font-size: 64px;
                font-weight: 900;
                color: {timer_color};
                line-height: 1.3;
            ">{timer_text}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("### 🧠 Solve this question:")
st.title(st.session_state.question)

# -----------------------
# HINT SYSTEM
# -----------------------

if st.session_state.hint:
    answer_value = st.session_state.answer

    if float(answer_value).is_integer():
        if int(answer_value) % 2 == 0:
            st.info("💡 Hint: The answer is even.")
        else:
            st.info("💡 Hint: The answer is odd.")
    else:
        st.info("💡 Hint: The answer is a decimal.")

# -----------------------
# ANSWER AND SKIP
# -----------------------

col1, col2 = st.columns([4, 1])

with col1:
    with st.form("answer_form", clear_on_submit=True):
        answer = st.text_input(
            "Your Answer",
            placeholder="Type your answer here...",
            key="answer_input"
        )

        submit = st.form_submit_button(
            "✅ Submit Answer",
            use_container_width=True
        )

with col2:
    st.write("")
    skip = st.button("⏭ Skip", use_container_width=True)

# -----------------------
# SKIP QUESTION
# -----------------------

if skip:
    if st.session_state.skip_tickets > 0:
        st.session_state.skip_tickets -= 1
        st.session_state.question, st.session_state.answer = (
            generate_question(difficulty)
        )
        st.rerun()
    else:
        st.warning("You need a Skip Ticket! Buy some in the shop.")

# -----------------------
# SUBMIT ANSWER
# -----------------------

if submit:

    if not answer.strip():
        st.warning("Please enter an answer.")

    else:
        try:
            guess = float(answer)

            is_correct = abs(
                guess - float(st.session_state.answer)
            ) < 0.01

            if is_correct:

                points = 10

                if st.session_state.momentum:
                    points += st.session_state.streak

                if (
                    st.session_state.overdrive
                    and st.session_state.streak >= 10
                ):
                    points *= 2

                if (
                    st.session_state.critical
                    and random.random() < 0.15
                ):
                    points *= 3
                    st.success("💥 CRITICAL HIT!")

                coins_earned = coin_rewards[difficulty]

                st.success(
                    f"🎉 Correct! +{points} points "
                    f"and +{coins_earned} coins!"
                )

                st.session_state.score += points
                st.session_state.coins += coins_earned
                st.session_state.xp += 10
                st.session_state.correct += 1
                st.session_state.streak += 1

                st.session_state.best_streak = max(
                    st.session_state.best_streak,
                    st.session_state.streak
                )

                if (
                    st.session_state.lucky
                    and st.session_state.correct % 10 == 0
                ):
                    reward = random.choice([25, 50, 100, 250])
                    st.session_state.coins += reward
                    st.success(f"🎁 Lucky Chest! +{reward} coins!")

            else:
                st.error(
                    f"❌ Wrong! Correct answer: "
                    f"{st.session_state.answer}"
                )

                st.session_state.wrong += 1
                st.session_state.lives -= 1
                st.session_state.streak = 0

            # -----------------------
            # LEVEL SYSTEM
            # -----------------------

            while st.session_state.xp >= st.session_state.level * 100:
                needed = st.session_state.level * 100
                st.session_state.xp -= needed
                st.session_state.level += 1
                st.balloons()
                st.success(
                    f"⭐ LEVEL UP! Level {st.session_state.level}!"
                )

            # -----------------------
            # REVIVE / GAME OVER
            # -----------------------

            if st.session_state.lives <= 0:
                if st.session_state.revive:
                    st.session_state.revive = False
                    st.session_state.lives = 3
                    st.success("❤️ REVIVED! You have 3 new lives!")
                else:
                    st.session_state.game_deadline = None
                    st.rerun()

            # -----------------------
            # NEXT QUESTION
            # -----------------------

            st.session_state.question, st.session_state.answer = (
                generate_question(difficulty)
            )

            # Timer deliberately NOT reset here
            st.rerun()

        except ValueError:
            st.warning("Please enter a valid number.")

# -----------------------
# UPGRADE STATUS
# -----------------------

st.divider()
st.subheader("⚡ Your Upgrades")

col1, col2, col3 = st.columns(3)

upgrades = [
    ("Momentum", "momentum"),
    ("Hint Giver", "hint"),
    ("Overdrive", "overdrive"),
    ("Critical Hit", "critical"),
    ("Lucky Chest", "lucky"),
    ("Revive", "revive")
]

for index, (name, key) in enumerate(upgrades):
    with [col1, col2, col3][index % 3]:
        if st.session_state[key]:
            st.success(f"✅ {name}")
        else:
            st.caption(f"🔒 {name}")
