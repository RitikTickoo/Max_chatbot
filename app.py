#importing required libraries
from flask import Flask,request,jsonify,render_template
from openai import OpenAI
from flask_cors import CORS
import os
import mysql.connector


#creating flask app
app=Flask(__name__)
CORS(app)

# integrating AI with the chatbot
client=OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_reply(user_message):
    reply=client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"system","content":"you are Max, a friendly chatbot"},
        {"role":"user","content":user_message}]
    )

    return reply.choices[0].message.content

# Railway database connection

db=mysql.connector.connect(
    host='metro.proxy.rlwy.net',
    password='DKHfRknSWeQZvwDnryNigQXUmpipOEkB',
   port=22489,
    user='root',
    database='railway'

)

cursor=db.cursor()

#creating table

cursor.execute("""
CREATE TABLE IF NOT EXISTS Chats(
id int AUTO_INCREMENT PRIMARY KEY,
user_message text NOT NULL,
bot_reply text NOT NULL,
created_at timestamp DEFAULT CURRENT_TIMESTAMP )
"""
)
db.commit()

#HOME-PAGE
@app.route('/')
def Home():
    return render_template("index.html")

#user-AI communication logic
@app.route('/chat',methods=['POST'])
def chat():
    user_message=request.json.get("message","")
    reply=generate_reply(user_message)
    cursor.execute(
        "INSERT INTO Chats(user_message,bot_reply) VALUES(%s, %s)",
        (user_message,reply)

    )
    db.commit()
    return jsonify({'response':reply})


if __name__=="__main__":
    app.run()