from flask import Flask, request, jsonify
from chatbot import get_response

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"response": "Invalid JSON in request"}), 400
        
        message = data.get("message", "").strip()
        if not message:
            return jsonify({"response": "Please provide a message."}), 400

        response = get_response(message)
        return jsonify({"response": response})
    
    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({"response": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"response": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)