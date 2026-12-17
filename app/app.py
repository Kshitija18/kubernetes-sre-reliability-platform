from flask import Flask, jsonify, request, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

# Total application HTTP requests
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of application HTTP requests",
    ["method", "endpoint"]
)

# Total HTTP 5xx errors
REQUEST_ERRORS = Counter(
    "app_http_errors_total",
    "Total number of HTTP 5xx errors",
    ["method", "endpoint", "status_code"]
)

# Application request latency
REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds",
    "Application HTTP request latency in seconds",
    ["endpoint"]
)


@app.before_request
def start_timer():
    request.start_time = time.monotonic()


@app.after_request
def record_metrics(response):

    # Exclude health checks and Prometheus scrapes
    if request.path in ["/health", "/metrics"]:
        return response

    endpoint = request.path

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=endpoint
    ).inc()

    duration = time.monotonic() - request.start_time

    REQUEST_LATENCY.labels(
        endpoint=endpoint
    ).observe(duration)

    # Count server-side HTTP errors
    if response.status_code >= 500:
        REQUEST_ERRORS.labels(
            method=request.method,
            endpoint=endpoint,
            status_code=str(response.status_code)
        ).inc()

    return response


@app.route("/")
def home():
    return jsonify({
        "application": "SRE Reliability Demo App",
        "status": "running",
        "message": "Welcome to our Kubernetes SRE project!",
        "version": "v2"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/slow")
def slow():
    time.sleep(2)
    return jsonify({
        "status": "success",
        "message": "Slow response simulation completed"
    }), 200


@app.route("/error")
def error():
    return jsonify({
        "status": "error",
        "message": "Simulated internal server error"
    }), 500


@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )
