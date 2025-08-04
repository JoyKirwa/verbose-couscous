from flask import Flask, request, jsonify,render_template
from engine import get_answer_from_query

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    query = data.get("query", "")
    
    if not query:
        return jsonify({"error": "Missing 'query' in request"}), 400

    answer = get_answer_from_query(query)
    return jsonify({"answer": answer})  



if __name__ == "__main__":
    app.run(debug=True)

