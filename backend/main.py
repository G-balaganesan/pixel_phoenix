# Main Flask Application

from flask import Flask
from flask_cors import CORS

from api.auth_routes import auth_routes
from api.threat_routes import threat_routes
from api.ai_routes import ai_routes
from api.commander_routes import commander_routes

app = Flask(__name__)
CORS(app)

# Register blueprints
app.register_blueprint(auth_routes)
app.register_blueprint(threat_routes)
app.register_blueprint(ai_routes)
app.register_blueprint(commander_routes)

@app.route('/', methods=['GET'])
def home():
    return {'status': 'Defense System API Running'}

@app.errorhandler(404)
def not_found(error):
    return {'error': 'Not Found'}, 404

@app.errorhandler(500)
def internal_error(error):
    return {'error': 'Internal Server Error'}, 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
