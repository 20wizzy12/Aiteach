import streamlit as st
import json
import os

# -----------------------------
# Progress storage (JSON file)
# -----------------------------
PROGRESS_FILE = "progress.json"

def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_progress(data):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f)

progress = load_progress()

# -----------------------------
# Subjects & Topics (BULKY version)
# -----------------------------
subjects = {
    "Math": {
        "Algebra": {
            "lesson": """
            Algebra is the study of using symbols (letters like x, y, z) to represent numbers. 
            It allows us to create general rules and solve problems without always knowing exact values.

            ✅ **Key concepts:**
            - Variables: Letters standing in for unknowns.
            - Expressions: 2x + 3, 4y - 7.
            - Equations: 2x + 3 = 7.
            - Solving: Find the number that makes it true.
            - Applications: Used in finance, science, and technology.

            Example: Solve 3x + 2 = 11.  
            Step 1: Subtract 2 → 3x = 9.  
            Step 2: Divide by 3 → x = 3.
            """,
            "quiz": {
                "Solve: 2x + 4 = 10": ["x=2", "x=3", "x=4"],
                "Which is an algebraic equation?": ["2+2=4", "2x+3=7", "100"],
                "If x=5, 3x+1 = ?": ["16", "14", "12"],
                "Opposite of multiplication?": ["Division", "Addition", "Subtraction"],
                "Solve: 7x = 35": ["x=5", "x=7", "x=3"],
            },
            "answers": ["x=3", "2x+3=7", "16", "Division", "x=5"]
        },
        "Geometry": {
            "lesson": """
            Geometry is the study of shapes, sizes, and spaces. It helps us understand 
            points, lines, angles, surfaces, and solids.

            ✅ **Key concepts:**
            - Triangle: Angles sum = 180°.
            - Square: 4 equal sides, 90° angles.
            - Circle: Defined by radius, diameter, circumference.
            - Angles: Acute (<90°), Right (90°), Obtuse (>90°).
            - Real-life: Architecture, construction, design.

            Example: A square has 4 sides and each angle = 90°. Total = 360°.
            """,
            "quiz": {
                "Angles of a triangle add up to?": ["90°", "180°", "360°"],
                "A hexagon has how many sides?": ["6", "7", "8"],
                "What is the radius of a circle with diameter 10?": ["5", "10", "20"],
                "An angle > 90° is called?": ["Acute", "Obtuse", "Right"],
                "Square’s total angles = ?": ["180°", "270°", "360°"],
            },
            "answers": ["180°", "6", "5", "Obtuse", "360°"]
        }
    },
    "Science": {
        "Biology": {
            "lesson": """
            Biology = the study of life. It examines plants, animals, humans, and microorganisms.

            ✅ **Key concepts:**
            - Cells: Building blocks of life.
            - Organs: Groups of tissues (heart, lungs).
            - Genetics: Traits passed down.
            - Ecology: Living things & environment.
            - Evolution: Species change over time.

            Example: The human heart has 4 chambers: 2 atria + 2 ventricles.
            """,
            "quiz": {
                "Unit of life?": ["Cell", "Atom", "Organ"],
                "Heart chambers?": ["2", "3", "4"],
                "Father of genetics?": ["Mendel", "Darwin", "Newton"],
                "Gas plants give in photosynthesis?": ["Oxygen", "Carbon dioxide", "Nitrogen"],
                "Which carries blood around body?": ["Veins", "Arteries", "Both"],
            },
            "answers": ["Cell", "4", "Mendel", "Oxygen", "Both"]
        },
        "Physics": {
            "lesson": """
            Physics = study of matter, motion, energy, and forces.

            ✅ **Key concepts:**
            - Force: Push/pull, unit = Newton.
            - Motion: Speed, velocity, acceleration.
            - Energy: Kinetic (moving), Potential (stored).
            - Gravity: Force pulling objects to Earth.
            - Electricity: Flow of electrons.

            Example: Newton’s 2nd Law → F = ma.
            """,
            "quiz": {
                "Unit of force?": ["Newton", "Joule", "Watt"],
                "Who discovered gravity?": ["Einstein", "Newton", "Tesla"],
                "F = ma is Newton’s ___ Law": ["1st", "2nd", "3rd"],
                "Energy in motion?": ["Potential", "Kinetic", "Thermal"],
                "Which force pulls objects down?": ["Gravity", "Friction", "Magnetism"],
            },
            "answers": ["Newton", "Newton", "2nd", "Kinetic", "Gravity"]
        }
    },
    "English": {
        "Grammar": {
            "lesson": """
            Grammar = rules for speaking and writing correctly.

            ✅ **Key concepts:**
            - Nouns, pronouns, verbs, adjectives, adverbs.
            - Subject-verb agreement (He runs, not He run).
            - Tenses: Past, present, future.
            - Sentence structure: Subject + Predicate.
            - Punctuation: commas, periods, etc.
            """,
            "quiz": {
                "Choose correct:": ["He go home", "He goes home"],
                "Plural of tooth?": ["Teeth", "Tooths", "Teeths"],
                "Which is a verb?": ["Jump", "Blue", "Fast"],
                "Past tense of run?": ["Ran", "Runned", "Runs"],
                "Which needs a capital letter?": ["nigeria", "Nigeria", "nigerian"],
            },
            "answers": ["He goes home", "Teeth", "Jump", "Ran", "Nigeria"]
        }
    },
    "History": {
        "World War II": {
            "lesson": """
            WWII (1939–1945) was a global conflict involving many nations.  
            It started with Germany invading Poland and ended with Japan’s surrender.

            ✅ **Key points:**
            - Leaders: Churchill (UK), Roosevelt (USA), Hitler (Germany).
            - Holocaust: Millions of Jews killed.
            - Ended 1945: USA dropped atomic bombs on Hiroshima & Nagasaki.
            """,
            "quiz": {
                "When did WWII start?": ["1939", "1945", "1914"],
                "When did WWII end?": ["1939", "1945", "1950"],
                "UK Prime Minister?": ["Churchill", "Roosevelt", "Hitler"],
                "Bomb dropped on Hiroshima?": ["Atomic Bomb", "Hydrogen Bomb", "Missile"],
                "Leader of Germany?": ["Hitler", "Stalin", "Mussolini"],
            },
            "answers": ["1939", "1945", "Churchill", "Atomic Bomb", "Hitler"]
        }
    },
    "Geography": {
        "Continents": {
            "lesson": """
            Earth has 7 continents: Africa, Asia, Europe, North America, South America, Antarctica, Australia.

            ✅ **Facts:**
            - Largest: Asia.
            - Smallest: Australia.
            - Africa = most countries.
            - Antarctica = coldest.
            """,
            "quiz": {
                "Largest continent?": ["Asia", "Africa", "Europe"],
                "Smallest continent?": ["Europe", "Australia", "Antarctica"],
                "Which continent has Sahara Desert?": ["Asia", "Africa", "Australia"],
                "Coldest continent?": ["Antarctica", "Europe", "North America"],
                "How many continents exist?": ["5", "6", "7"],
            },
            "answers": ["Asia", "Australia", "Africa", "Antarctica", "7"]
        }
    },
    "Computer Science": {
        "Programming": {
            "lesson": """
            Programming = writing instructions for computers.

            ✅ **Key concepts:**
            - Languages: Python, Java, C++.
            - Variables store data.
            - If-statements control flow.
            - Loops repeat code.
            - Functions group tasks.
            """,
            "quiz": {
                "Python is a ___?": ["Language", "Snake", "App"],
                "Symbol for comments in Python?": ["//", "#", "--"],
                "Which is NOT a language?": ["Python", "HTML", "Banana"],
                "Loop that repeats forever?": ["while True", "for i", "if else"],
                "Which stores values?": ["Variable", "Loop", "Function"],
            },
            "answers": ["Language", "#", "Banana", "while True", "Variable"]
        }
    }
}

# -----------------------------
# Streamlit App
# -----------------------------
st.title("📘 Student Learning Hub")
st.sidebar.title("📚 Subjects")

# Subject selection
subject = st.sidebar.radio("Choose a subject:", list(subjects.keys()))

# Topic selection
topic = st.sidebar.radio("Choose a topic:", list(subjects[subject].keys()))

# Get content
content = subjects[subject][topic]

# Show lesson
st.header(f"{subject} - {topic}")
st.subheader("📖 Lesson")
st.write(content["lesson"])

# Quiz Section
st.subheader("📝 Quiz")
score = 0
answers = []

for i, (question, options) in enumerate(content["quiz"].items()):
    answer = st.radio(question, options, key=f"{subject}-{topic}-{i}")
    answers.append(answer)

if st.button("Submit Quiz"):
    correct = content["answers"]
    score = sum([1 for i, ans in enumerate(answers) if ans == correct[i]])
    st.success(f"✅ You scored {score}/{len(correct)}")

    # Save progress
    if subject not in progress:
        progress[subject] = {}
    progress[subject][topic] = score
    save_progress(progress)

# Progress Tracker
st.sidebar.subheader("📊 Your Progress")
if progress:
    for subj, topics in progress.items():
        for top, scr in topics.items():
            st.sidebar.write(f"{subj} - {top}: {scr} points")
else:
    st.sidebar.write("No progress yet.")
