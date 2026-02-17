import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(page_title="AI Learning Dashboard", layout="wide")
st.title("🎓 AI Personalized Learning Recommendation System")

# ---------------------------------------------------
# 1️⃣ USER PROFILE
# ---------------------------------------------------

st.sidebar.header("👤 User Profile")

name = st.sidebar.text_input("Enter Name")
course = st.sidebar.selectbox("Course Enrolled", ["AIML", "Java", "Web Development", "Python"])
skill = st.sidebar.selectbox("Skill Level", ["Beginner", "Intermediate", "Advanced"])
interest = st.sidebar.selectbox("Interest Area", ["AI", "Web Dev", "Competitive Programming"])

st.write(f"## Welcome {name} 👋")
st.write(f"**Course:** {course} | **Skill Level:** {skill} | **Interest:** {interest}")

# ---------------------------------------------------
# 2️⃣ DATA COLLECTION
# ---------------------------------------------------

st.header("📚 Enter Topic Performance")

topics = ["Basics", "Loops", "Functions", "OOPS", "Projects"]

data = []

for topic in topics:
    st.subheader(topic)
    quiz = st.slider(f"{topic} Quiz Score", 0, 100, 50)
    assignment = st.slider(f"{topic} Assignment Marks", 0, 100, 50)
    time_spent = st.slider(f"{topic} Time Spent (hrs)", 1, 10, 3)

    data.append([topic, quiz, assignment, time_spent])

df = pd.DataFrame(data, columns=["Topic", "Quiz", "Assignment", "Time"])

# ---------------------------------------------------
# 3️⃣ ML MODEL
# ---------------------------------------------------

train_data = {
    "Quiz": [90,80,70,60,50,40,30,85,75,65],
    "Assignment": [92,78,72,68,55,45,35,88,74,60],
    "Time": [2,3,4,5,6,7,8,3,4,5],
    "Performance": ["Excellent","Excellent","Good","Good","Average",
                    "Needs Improvement","Needs Improvement",
                    "Excellent","Good","Average"]
}

train_df = pd.DataFrame(train_data)

X_train = train_df[["Quiz","Assignment","Time"]]
y_train = train_df["Performance"]

model = RandomForestClassifier()
model.fit(X_train, y_train)

# ---------------------------------------------------
# 4️⃣ ANALYSIS
# ---------------------------------------------------

if st.button("Analyze Performance"):

    predictions = []
    weak_topics = []
    strong_topics = []

    for index, row in df.iterrows():
        input_data = np.array([[row["Quiz"], row["Assignment"], row["Time"]]])
        pred = model.predict(input_data)[0]
        predictions.append(pred)

        if pred == "Needs Improvement":
            weak_topics.append(row["Topic"])
        if pred == "Excellent":
            strong_topics.append(row["Topic"])

    df["Performance"] = predictions

    st.write("## 📊 Topic-wise Performance")
    st.dataframe(df)

        # ---------------------------------------------------
    # 5️⃣ PROFESSIONAL BARPLOT (COOLWARM COLORS)
    # ---------------------------------------------------

    st.subheader("📈 Topic Performance Visualization")

    sns.set_style("whitegrid")

    # Convert to long format
    df_melted = df.melt(id_vars="Topic",
                        value_vars=["Quiz", "Assignment"],
                        var_name="Type",
                        value_name="Score")

    # Create coolwarm palette (multiple shades)
    palette = sns.color_palette("coolwarm", len(df_melted["Topic"].unique()))

    fig, ax = plt.subplots(figsize=(12,6))

    sns.barplot(
        data=df_melted,
        x="Topic",
        y="Score",
        hue="Type",
        palette="coolwarm",
        ax=ax
    )

    ax.set_title("Quiz vs Assignment Scores by Topic", fontsize=16)
    ax.set_ylim(0, 100)
    ax.set_ylabel("Score")
    ax.set_xlabel("Topics")

    st.pyplot(fig)

    # ---------------------------------------------------
    # 6️⃣ PERFORMANCE SUMMARY
    # ---------------------------------------------------

    avg_score = (df["Quiz"].mean() + df["Assignment"].mean()) / 2

    st.subheader("📊 Performance Summary")

    if weak_topics:
        st.warning(f"Weak Topics: {weak_topics}")
        st.write("👉 Focus on revising these with beginner tutorials and practice problems.")

    if strong_topics:
        st.success(f"Strong Topics: {strong_topics}")
        st.write("👉 You are ready for advanced concepts in these topics.")

    # ---------------------------------------------------
    # 7️⃣ PERSONALIZED ROADMAP
    # ---------------------------------------------------

    st.subheader("🎯 Personalized Learning Roadmap")

    if interest == "AI":

        st.markdown("## 🤖 AIML Learning Path")

        if skill == "Beginner":
            st.write("1️⃣ Learn Python Basics")
            st.write("2️⃣ Numpy & Pandas")
            st.write("3️⃣ Machine Learning Fundamentals")

        elif skill == "Intermediate":
            st.write("1️⃣ Supervised & Unsupervised Learning")
            st.write("2️⃣ Model Evaluation")
            st.write("3️⃣ ML Projects")

        else:
            st.write("1️⃣ Deep Learning")
            st.write("2️⃣ NLP / Computer Vision")
            st.write("3️⃣ Model Deployment")

        st.markdown("### 📺 YouTube")
        st.markdown("[Machine Learning Full Course](https://www.youtube.com/watch?v=GwIo3gDZCVQ)")

        st.markdown("### 📘 Learn From")
        st.write("• YouTube")
        st.write("• NPTEL Machine Learning by IIT")
        st.write("• Kaggle Practice")

    elif interest == "Web Dev":

        st.markdown("## 🌐 Web Development Path")

        if skill == "Beginner":
            st.write("1️⃣ HTML, CSS")
            st.write("2️⃣ JavaScript")
            st.write("3️⃣ Build Websites")

        elif skill == "Intermediate":
            st.write("1️⃣ React")
            st.write("2️⃣ Backend Development")
            st.write("3️⃣ Full Stack Projects")

        else:
            st.write("1️⃣ System Design")
            st.write("2️⃣ Advanced Backend")
            st.write("3️⃣ Deploy Applications")

        st.markdown("### 📺 YouTube")
        st.markdown("[Full Web Development Course](https://www.youtube.com/watch?v=Q33KBiDriJY)")

        st.markdown("### 📘 Learn From")
        st.write("• YouTube")
        st.write("• NPTEL Programming Courses")

    else:

        st.markdown("## 💻 Competitive Programming Path")

        if skill == "Beginner":
            st.write("1️⃣ Basic Data Structures")
            st.write("2️⃣ Solve Easy Problems")
            st.write("3️⃣ Daily Practice")

        elif skill == "Intermediate":
            st.write("1️⃣ Advanced DS")
            st.write("2️⃣ Recursion")
            st.write("3️⃣ Weekly Contests")

        else:
            st.write("1️⃣ Dynamic Programming")
            st.write("2️⃣ Graph Algorithms")
            st.write("3️⃣ Codeforces / LeetCode")

        st.markdown("### 📺 YouTube")
        st.markdown("[Data Structures Full Course](https://www.youtube.com/watch?v=RBSGKlAvoiM)")

        st.markdown("### 📘 Learn From")
        st.write("• YouTube")
        st.write("• NPTEL DSA")
        st.write("• LeetCode / Codeforces")

    # ---------------------------------------------------
    # 8️⃣ WEEKLY REPORT
    # ---------------------------------------------------

    st.subheader("🗓 Weekly Performance Report")

    if avg_score > 80:
        st.success("Outstanding Progress 🚀")
    elif avg_score > 60:
        st.info("Good Progress 👍")
    else:
        st.error("Needs Improvement ⚠ Focus on fundamentals.")
