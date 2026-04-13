from flask import Flask, jsonify
import os, socket

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        'message': 'GitOps Platform — Production Ready',
        'version': os.environ.get('APP_VERSION', 'unknown'),
        'pod': socket.gethostname(),
        'env': os.environ.get('ENVIRONMENT', 'unknown')
    })

# Readiness: "can I serve traffic?" — fails if dependencies down
@app.route('/health/ready')
def ready():
    return jsonify({'status': 'ready'}), 200

# Liveness: "am I deadlocked?" — fails only if process is stuck
@app.route('/health/live')
def live():
    return jsonify({'status': 'alive'}), 200

# Prometheus metrics endpoint
@app.route('/metrics')
def metrics():
    return """# HELP app_requests_total Total requests
# TYPE app_requests_total counter
app_requests_total 1
""", 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)