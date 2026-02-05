#importing required libraries
from flask import Flask,request,jsonify,render_template
from openai import OpenAI
from flask_cors import CORS
import os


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

#HOME-PAGE
@app.route('/')
def Home():
    return render_template("index.html")

#user-AI communication logic
@app.route('/chat',methods=['POST'])
def chat():
    user_message=request.json.get("message","")
    reply=generate_reply(user_message)
    return jsonify({'response':reply})


if __name__=="__main__":
    app.run()