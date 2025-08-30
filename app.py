from flask import Flask, render_template, redirect, url_for, session, request
import os
import mysql.connector
from chatBot.general_qna import general_questions
import markdown
from dotenv import load_dotenv
import random


id_min = 1000
id_max = 9999


host = os.getenv("host")
user = os.getenv("user")
password = os.getenv("password")
database = os.getenv("db")
port = int(os.getenv("port"))
ssl_ca = os.getenv("ss")

conn = mysql.connector.connect(
    host= host,       # or IP address of the MySQL server
    user=user,   # MySQL username
    password=password,  # MySQL password
    database=database,   # optional, you can also connect without specifying db
    port = port,
    ssl_ca = ssl_ca
)



app = Flask(__name__)
app.secret_key = "This is the secret key"

# @app.route("/login-page")
# def login_page():
#     if 'email' in session:
#         return redirect(url_for('index'))
#     return render_template("login.html")

# @app.route("/login", methods = ['POST'])
# def login():

#     email_id = request.form.get("email")
    

#     cursor = conn.cursor()
#     query = "SELECT * FROM customers"
#     cursor.execute(query)
    

#     result = cursor.fetchall()
#     cursor.close()
#     emails = []
#     for i in result:
#         emails.append(i[0])
    
#     if email_id in emails:
#         session['email'] = email_id
#         return redirect(url_for('index'))

#     else:
#         cursor = conn.cursor()
#         query = "INSERT INTO customers (email_id) VALUES (%s)"
#         cursor.execute(query,(email_id,))
#         conn.commit()


#         session['email'] = email_id
#         return redirect(url_for('index'))

    


@app.route("/")
def index():
    # set the session only inside a request
    if 'session_id' not in session:
        session['session_id'] = random.randint(id_min, id_max)
        session['user_input'] = []
        session['ai'] = []
    

        return redirect(url_for('index'))
    
    else:
        return render_template("index.html",users = session['session_id'], ai = session['ai'])


from flask import jsonify

@app.route("/get-recommendations", methods=['POST'])
def recommendations():
    if 'session_id' in session:
        user_input = request.form.get("user_input")
        answer = general_questions(user_input=user_input, session_id=session['session_id'])
        formatted_answer = markdown.markdown(answer)

        # Save in session
        user_inputs_list = session.get("user_input", [])
        ai_answers_list = session.get("ai", [])

        user_inputs_list.append(user_input)
        ai_answers_list.append(formatted_answer)

        session['user_input'] = user_inputs_list
        session['ai'] = ai_answers_list

        # Return as JSON for frontend
        return jsonify({"user": user_input, "ai": formatted_answer})
    else:
        return jsonify({"error": "No session found"}), 400



if __name__ == "__main__":
    app.run(debug=True)
