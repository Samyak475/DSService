from flask import Flask
from flask import request,jsonify
from services.messageService import messageService
app = Flask(__name__);
app.config.from_pyfile('config.py')

messageService = messageService()

@app.route('/ds/v1/message',methods=['POST'])
def handle_message():
    message = request.json.get('message')
    result = messageService.process_message(message)
    if result :
        return jsonify(result.model_dump())
    return jsonify({"error": "Not a bank SMS"}), 400

if __name__ == "__main__":
    app.run(host="localhost",port=8000,debug=True)