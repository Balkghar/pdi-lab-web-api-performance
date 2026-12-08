"""Simple Flask API with two query endpoints."""
import os
import time
from flask import Flask
import queries
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST, Gauge

HOSTNAME = os.getenv('HOSTNAME', 'unknown')

app = Flask(__name__)

# ----------------------------------------------------------------------------
# Prometheus metrics
# ----------------------------------------------------------------------------
# A simple gauge is used instead of a histogram to keep things simple.
request_duration = Gauge(
    'request_duration_seconds',
    'Duration of the most recent query request in seconds',
    ['endpoint'],
)


# ----------------------------------------------------------------------------
# API Endpoints
# ----------------------------------------------------------------------------
@app.route('/query1', methods=['GET'])
def query1():
    """Handle GET requests to /query1 endpoint."""
    # Simulate a simple computation
    start_time = time.perf_counter()
    queries.query_fast()
    request_duration.labels(endpoint='/query1').set(time.perf_counter() - start_time)
    return 'OK '+HOSTNAME, 200


@app.route('/query2', methods=['GET'])
def query2():
    """Handle GET requests to /query2 endpoint."""
    # Simulate a very complex computation
    start_time = time.perf_counter()
    queries.query_slow()
    request_duration.labels(endpoint='/query2').set(time.perf_counter() - start_time)
    return 'OK '+HOSTNAME, 200


# ----------------------------------------------------------------------------
# Prometheus Metrics Endpoint
# ----------------------------------------------------------------------------
@app.route('/metrics')
def metrics():
    """Prometheus metrics endpoint."""
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}
