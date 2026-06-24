from flask import Flask, request, jsonify, render_template
import pickle
from flask_cors import CORS 

app = Flask(__name__)
CORS(app)
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['message']
    
    vect = vectorizer.transform([data])
    result = model.predict(vect)[0]
    
    return jsonify({"prediction": result})

if __name__ == "__main__":
    app.run(debug=True, port=50066)