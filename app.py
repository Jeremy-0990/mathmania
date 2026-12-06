
import streamlit as st
import random
import math
import time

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

    # Upgrades
    "momentum": False,
    "hint": False,
    "overdrive": False,
    "critical": False,
    "lucky": False,
    "revive": False,

    "skip_tickets": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# -----------------------
# NEW GAME
# -----------------------

def new_game():
    for key, value in defaults.items():
        st.session_state[key] = value


if st.sidebar.button("🔄 New Game"):
    new_game()
    st.rerun()


# -----------------------
# PLAYER
# -----------------------

st.title("🧮 Math Mania Ultimate")

player = st.sidebar.text_input(
    "Player Name",
    placeholder="Enter your name..."
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Beginner", "Medium", "Advanced"]
)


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

        kind = random.choice(
            ["percent", "multiply", "mixed"]
        )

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

        kind = random.choice(
            ["power", "sqrt", "algebra"]
        )

        if kind == "power":
            a = random.randint(2, 8)
            b = random.randint(2, 4)
            return f"{a}^{b}", a ** b

        elif kind == "sqrt":
            n = random.choice(
                [4, 9, 16, 25, 36, 49, 64, 81, 100]
            )
            return f"√{n}", int(math.sqrt(n))

        else:
            x = random.randint(1, 20)
            return f"x + 5 = {x + 5}", x


# -----------------------
# FIRST QUESTION
# -----------------------

if st.session_state.question == "":
    q, a = generate_question(difficulty)
    st.session_state.question = q
    st.session_state.answer = a


# -----------------------
# SIDEBAR STATS
# -----------------------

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

st.sidebar.metric(
    "⏭ Skip Tickets",
    st.session_state.skip_tickets
)


# -----------------------
# SHOP
# -----------------------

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


if st.sidebar.button("⚡ Momentum (50)"):
    if not st.session_state.momentum:
        purchase_upgrade("Momentum", 50, "momentum")
    else:
        st.sidebar.info("Already owned!")

if st.sidebar.button("💡 Hint Giver (100)"):
    if not st.session_state.hint:
        purchase_upgrade("Hint Giver", 100, "hint")
    else:
        st.sidebar.info("Already owned!")

if st.sidebar.button("⏭ Skip Tickets (100)"):
    purchase_upgrade("Skip Tickets", 100, "skip_tickets")

if st.sidebar.button("🚀 Overdrive (200)"):
    if not st.session_state.overdrive:
        purchase_upgrade("Overdrive", 200, "overdrive")
    else:
        st.sidebar.info("Already owned!")

if st.sidebar.button("💥 Critical Hit (500)"):
    if not st.session_state.critical:
        purchase_upgrade("Critical Hit", 500, "critical")
    else:
        st.sidebar.info("Already owned!")

if st.sidebar.button("🎁 Lucky Chest (600)"):
    if not st.session_state.lucky:
        purchase_upgrade("Lucky Chest", 600, "lucky")
    else:
        st.sidebar.info("Already owned!")

if st.sidebar.button("❤️ Revive (1000)"):
    if not st.session_state.revive:
        purchase_upgrade("Revive", 1000, "revive")
    else:
        st.sidebar.info("Already owned!")


# -----------------------
# GAME OVER CHECK
# -----------------------

if st.session_state.lives <= 0:

    if st.session_state.revive:

        st.session_state.revive = False
        st.session_state.lives = 3

        st.success("❤️ Revived! You have 3 new lives!")

    else:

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
# GAME
# -----------------------

if player:

    st.subheader(f"👋 Welcome, {player}!")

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
    # ANSWER FORM
    # -----------------------

    col1, col2 = st.columns([4, 1])

    with col1:

        with st.form(
            "answer_form",
            clear_on_submit=True
        ):

            answer = st.text_input(
                "Your Answer",
                placeholder="Type answer and press Enter...",
                key="answer_input"
            )

            submit = st.form_submit_button(
                "✅ Submit Answer",
                use_container_width=True
            )

    with col2:

        st.write("")

        skip = st.button(
            "⏭ Skip",
            use_container_width=True
        )

    # -----------------------
    # SKIP QUESTION
    # -----------------------

    if skip:

        if st.session_state.skip_tickets > 0:

            st.session_state.skip_tickets -= 1

            q, a = generate_question(difficulty)

            st.session_state.question = q
            st.session_state.answer = a

            st.rerun()

        else:

            st.warning(
                "You need a Skip Ticket! Buy some in the shop."
            )

    # -----------------------
    # SUBMIT ANSWER
    # -----------------------

    if submit:

        if not answer.strip():

            st.warning("Please enter an answer.")

        else:

            try:

                guess = float(answer)

                correct = abs(
                    guess - float(st.session_state.answer)
                ) < 0.01

                # -----------------------
                # CORRECT ANSWER
                # -----------------------

                if correct:

                    points = 10

                    # Momentum
                    if st.session_state.momentum:
                        points += st.session_state.streak

                    # Overdrive
                    if (
                        st.session_state.overdrive
                        and st.session_state.streak >= 10
                    ):
                        points *= 2

                    # Critical Hit
                    if (
                        st.session_state.critical
                        and random.random() < 0.15
                    ):

                        points *= 3

                        st.success("💥 CRITICAL HIT!")

                    st.success(
                        f"🎉 Correct! +{points} points!"
                    )

                    st.session_state.score += points
                    st.session_state.coins += 5
                    st.session_state.xp += 10

                    st.session_state.correct += 1
                    st.session_state.streak += 1

                    st.session_state.best_streak = max(
                        st.session_state.best_streak,
                        st.session_state.streak
                    )

                    # Lucky Chest
                    if (
                        st.session_state.lucky
                        and st.session_state.correct % 10 == 0
                    ):

                        reward = random.choice(
                            [25, 50, 100, 250]
                        )

                        st.session_state.coins += reward

                        st.success(
                            f"🎁 Lucky Chest! +{reward} coins!"
                        )

                # -----------------------
                # WRONG ANSWER
                # -----------------------

                else:

                    st.error(
                        f"❌ Wrong! Correct answer: {st.session_state.answer}"
                    )

                    st.session_state.wrong += 1
                    st.session_state.lives -= 1
                    st.session_state.streak = 0

                # -----------------------
                # LEVEL SYSTEM
                # -----------------------

                needed = st.session_state.level * 100

                while st.session_state.xp >= needed:

                    st.session_state.xp -= needed
                    st.session_state.level += 1

                    st.balloons()

                    st.success(
                        f"⭐ LEVEL UP! Level {st.session_state.level}!"
                    )

                    needed = st.session_state.level * 100

                # -----------------------
                # GAME OVER / REVIVE
                # -----------------------

                if st.session_state.lives <= 0:

                    if st.session_state.revive:

                        st.session_state.revive = False
                        st.session_state.lives = 3

                        st.success("❤️ REVIVED! 3 new lives!")

                    else:

                        st.rerun()

                # -----------------------
                # NEXT QUESTION
                # -----------------------

                time.sleep(0.3)

                q, a = generate_question(difficulty)

                st.session_state.question = q
                st.session_state.answer = a

                st.rerun()

            except ValueError:

                st.warning(
                    "Please enter a valid number."
                )

else:

    st.info(
        "👈 Enter your Player Name in the sidebar to start playing!"
    )


# -----------------------
# UPGRADE STATUS
# -----------------------

if player:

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