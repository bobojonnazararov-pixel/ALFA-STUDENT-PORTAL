from flask import Flask, render_template_string, request, redirect, session

app = Flask(__name__)
app.secret_key = "ALFA-CHANGE-THIS-SECRET"

PAGE = """
<!DOCTYPE html>
<html lang="tg">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ALFA STUDENT PORTAL</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#f3f6fc;font-family:Arial;color:#172b4d}
header{background:#102b59;color:white;padding:22px}
header h1{margin:0}
nav{display:flex;gap:18px;flex-wrap:wrap;margin-top:18px}
nav a{color:white;text-decoration:none}
main{max-width:1100px;margin:25px auto;padding:15px}
.hero{background:linear-gradient(120deg,#102b59,#2672c8);color:white;padding:30px;border-radius:18px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:15px;margin-top:20px}
.card{background:white;padding:20px;border-radius:14px;box-shadow:0 4px 15px #0001}
.card h3{margin-top:0;color:#1754a5}
button{background:#1754a5;color:white;border:0;padding:12px;border-radius:8px;width:100%;font-size:16px}
input{padding:12px;width:100%;margin:8px 0;border:1px solid #ccd5e3;border-radius:8px}
footer{text-align:center;padding:25px;color:#64748b}
</style>
</head>
<body>
<header>
<h1>🎓 ALFA STUDENT PORTAL</h1>
<p>Портали электронии донишҷӯён</p>
<nav>
<a href="/">Асосӣ</a>
<a href="/news">Хабарҳо</a>
<a href="/faculties">Факултетҳо</a>
<a href="/cabinet">Кабинети донишҷӯ</a>
</nav>
</header>
<main>
{% if page == 'home' %}
<div class="hero">
<h2>Хуш омадед ба ALFA STUDENT PORTAL</h2>
<p>Ҳамаи хизматрасониҳои таълимӣ дар як ҷой.</p>
</div>
<div class="grid">
<div class="card"><h3>📚 Баҳоҳо</h3><p>Натиҷаи имтиҳонҳо ва баҳогузорӣ.</p></div>
<div class="card"><h3>📅 Ҷадвали дарсҳо</h3><p>Ҷадвали дарсҳои донишҷӯён.</p></div>
<div class="card"><h3>📊 GPA</h3><p>Ҳисобкунии нишондиҳандаи таҳсил.</p></div>
<div class="card"><h3>✅ Давомот</h3><p>Назорати ҳозиршавӣ ба дарсҳо.</p></div>
</div>
{% elif page == 'news' %}
<div class="card"><h2>Хабарҳо</h2><p>Дар ин бахш хабарҳои донишгоҳ ҷойгир карда мешаванд.</p></div>
{% elif page == 'faculties' %}
<div class="card"><h2>Факултетҳо</h2><p>Маълумот дар бораи факултетҳо ва ихтисосҳо.</p></div>
{% elif page == 'login' %}
<div class="card">
<h2>Воридшавӣ ба кабинет</h2>
<form method="post">
<input name="username" placeholder="Логин" required>
<input name="password" type="password" placeholder="Парол" required>
<button>Ворид шудан</button>
</form>
<p>Ҳисоби санҷишӣ: student / 12345</p><p style="text-align:center;color:#1754a5;font-weight:bold">Донишгоҳи байналмилалии сайёҳӣ ва соҳибкорӣ</p><p style="text-align:center;color:#1754a5;font-weight:bold">Донишгоҳи байналмилалии сайёҳӣ ва соҳибкорӣ</p><h3 style="text-align:center;color:#102b59;font-weight:bold;text-transform:uppercase">ДОНИШГОҲИ БАЙНАЛМИЛАЛИИ САЙЁҲӢ ВА СОҲИБКОРӢ</h3>
</div>
{% elif page == 'cabinet' %}
{% if session.get('student') %}
<div class="card"><h2>Кабинети донишҷӯ</h2><p>Хуш омадед, {{session.student}}!</p></div>
<div class="grid">
<div class="card"><h3>Баҳоҳо</h3><p>Ҳоло маълумот ворид нашудааст.</p></div>
<div class="card"><h3>Ҷадвали дарсҳо</h3><p>Ҳоло маълумот ворид нашудааст.</p></div>
<div class="card"><h3>GPA</h3><p>Ҳисоб карда нашудааст.</p></div>
<div class="card"><h3>Давомот</h3><p>Ҳоло маълумот ворид нашудааст.</p></div>
</div>
<a href="/logout">Баромадан</a>
{% else %}
<div class="card"><h2>Барои ворид шудан ба кабинет</h2><a href="/login">Воридшавӣ</a></div>
{% endif %}
{% endif %}
</main>
<footer>ALFA STUDENT PORTAL © 2026</footer>
</body>
</html>
"""

def show(page):
    return render_template_string(PAGE, page=page)

@app.route("/")
def home():
    return show("home")

@app.route("/news")
def news():
    return show("news")

@app.route("/faculties")
def faculties():
    return show("faculties")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        if request.form.get("username") == "student" and request.form.get("password") == "12345":
            session["student"] = "Донишҷӯ"
            return redirect("/cabinet")
        return "Логин ё парол нодуруст аст. <a href='/login'>Боз кӯшиш кунед</a>"
    return show("login")

@app.route("/cabinet")
def cabinet():
    return show("cabinet")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
