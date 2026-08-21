# import libs.
import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI

# create an app
app = Flask(__name__)

#Load the env file and API_key inside
load_dotenv()
api_key = os.getenv("Groq_API")

#Create Client 
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
    )

@app.route('/')
def testing():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    query = request.form.get("query")   #should match the input var name in html file

    response = client.responses.create(
        input=[
            {"role": "user", "content": query},
            {"role": "system", "content": "Act like a helpful personal assistant as named 'Friday'. Treat & reply user as 'Boss'."}
        ],
        model="openai/gpt-oss-20b",
        temperature=0.6,
        max_output_tokens=1024
    )

    answer = response.output_text.strip()
    return jsonify({"response" : answer}), 200

@app.route('/summarize', methods=['POST'])
def summary():
    my_email = request.form.get("email")        #should match the input var name in html file
    prompt = f"Summarize the given email into 2-3 sentences.{my_email}"

    response = client.responses.create(
        input=[
            {"role": "user", "content": prompt},
            {"role": "system", "content": "Act like an Expert email summarizer as named 'Friday'. Treat & reply user as 'Boss'."}
        ],
        model="openai/gpt-oss-20b",
        temperature=0.2,
        max_output_tokens=512
    )

    summary = response.output_text.strip()
    return jsonify({"response" : summary}), 200

if __name__ == "__main__":
    app.run(debug=True)