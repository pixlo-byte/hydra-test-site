import os
from flask import Flask, request, render_template_string

app = Flask(__name__)

TEST_USER = "owner"
TEST_PASS = "Durganandhan17"

LOGIN_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Test Login Lab</title>
<style>
  body { font-family: Arial, sans-serif; background: #0f0f0f; color: #eee; display: flex;
         justify-content: center; align-items: center; height: 100vh; margin: 0; }
  .box { background: #1a1a1a; padding: 2rem 2.5rem; border-radius: 10px;
         box-shadow: 0 0 20px rgba(57,230,31,0.15); width: 300px; border: 1px solid #2a2a2a; }
  h2 { margin-top: 0; text-align: center; color: #39e61f; }
  p.sub { text-align: center; color: #888; font-size: 0.8rem; margin-top: -0.5rem; }
  input { width: 100%; padding: 0.6rem; margin: 0.4rem 0; box-sizing: border-box;
          border: 1px solid #333; border-radius: 4px; background: #111; color: #eee; }
  button { width: 100%; padding: 0.6rem; margin-top: 0.8rem; background: #39e61f;
           color: #000; font-weight: bold; border: none; border-radius: 4px; cursor: pointer; }
  button:hover { opacity: 0.85; }
  .msg { text-align: center; margin-top: 1rem; font-weight: bold; }
  .ok { color: #39e61f; }
  .bad { color: #ff5555; }
</style>
</head>
<body>
  <div class="box">
    <h2>Test Login Lab</h2>
    <p class="sub">For your own authorized security testing only</p>
    <form method="POST" action="/login">
      <input type="text" name="username" placeholder="Username" required>
      <input type="password" name="password" placeholder="Password" required>
      <button type="submit">Log in</button>
    </form>
    {% if message %}
      <div class="msg {{ 'ok' if success else 'bad' }}">{{ message }}</div>
    {% endif %}
  </div>
</body>
</html>
"""

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template_string(LOGIN_PAGE, message=None, success=False)

    user = request.form.get('username')
    pw = request.form.get('password')

    if user == TEST_USER and pw == TEST_PASS:
        return render_template_string(LOGIN_PAGE, message="Welcome admin", success=True), 200
    else:
        return render_template_string(LOGIN_PAGE, message="Invalid credentials", success=False), 401

@app.route('/')
def home():
    return '<p style="font-family:sans-serif">Test site running. Go to <a href="/login">/login</a>.</p>'

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
