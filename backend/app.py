"""Simple Flask API with two query endpoints."""
import os
import time
from flask import Flask
import queries
HOSTNAME = os.getenv('HOSTNAME', 'unknown')

app = Flask(__name__)

# ----------------------------------------------------------------------------
# Prometheus metrics
# ----------------------------------------------------------------------------
# A simple gauge is used instead of a histogram to keep things simple.
### Add your code here ###


# ----------------------------------------------------------------------------
# API Endpoints
# ----------------------------------------------------------------------------
@app.route('/query1', methods=['GET'])
def query1():
    """Handle GET requests to /query1 endpoint."""
    # Simulate a simple computation
    queries.query_fast()
    return 'OK '+HOSTNAME, 200


@app.route('/query2', methods=['GET'])
def query2():
    """Handle GET requests to /query2 endpoint."""
    # Simulate a very complex computation
    queries.query_slow()
    return 'OK '+HOSTNAME, 200


# ----------------------------------------------------------------------------
# Prometheus Metrics Endpoint
# ----------------------------------------------------------------------------
## Add your code here ###
