from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)
def calculate_team_match(my_role, my_skills, other_role, other_skills, my_exp, other_exp):

    score = 0

    # Role compatibility
    if my_role != other_role:
        score += 40
    else:
        score += 20

    # Skill compatibility
    my_skill_list = set(
        skill.strip().lower()
        for skill in my_skills.split(",")
    )

    other_skill_list = set(
        skill.strip().lower()
        for skill in other_skills.split(",")
    )

    common_skills = my_skill_list.intersection(other_skill_list)

    if len(common_skills) > 0:
        score += min(len(common_skills) * 10, 30)
    else:
        score += 15

    # Experience compatibility
    if my_exp == other_exp:
        score += 20
    else:
        score += 10

    if score > 100:
        score = 100

    return score

# Home Page
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/index")
def index():
    return render_template("index.html")


# About Page
@app.route("/about")
def about():
    return render_template("about.html")


# Register Page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form.get("fullname")
        email = request.form.get("email")
        college = request.form.get("college")
        year = request.form.get("year")

        skills = ", ".join(request.form.getlist("skills"))

        role = request.form.get("role")
        experience = request.form.get("experience")
        github = request.form.get("github")
        linkedin = request.form.get("linkedin")
        bio = request.form.get("bio")

        conn = sqlite3.connect("hackmeet.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO users
        (fullname, email, college, year, skills, role, experience, github, linkedin, bio)

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            fullname,
            email,
            college,
            year,
            skills,
            role,
            experience,
            github,
            linkedin,
            bio
        ))

        conn.commit()
        conn.close()

        return redirect("/matches")

    return render_template("register.html")


# Matches Page
@app.route("/matches")
def matches():

    conn = sqlite3.connect("hackmeet.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()

    matched_users = []

    if users:

        current_user = users[-1]

        for user in users:

            if user[0] != current_user[0]:

                score = calculate_team_match(
                    current_user[6],
                    current_user[5],
                    user[6],
                    user[5],
                    current_user[7],
                    user[7]
                )

                matched_users.append(
                    (user, score)
                )
                matched_users.sort(key=lambda x: x[1], reverse=True)

    return render_template(
        "matches.html",
        users=matched_users
    )
# Profile Page
@app.route("/profile/<int:user_id>")
def profile(user_id):

    conn = sqlite3.connect("hackmeet.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id=?", (user_id,))
    user = cursor.fetchone()

    conn.close()

    return render_template("profile.html", user=user)


if __name__ == "__main__":
    app.run(debug=True)