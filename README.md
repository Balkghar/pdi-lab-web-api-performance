Study case - Web API Performance
================================

The learning goals of this lab are:

- learn to generate synthetic HTTP traffic,
- instrument a Python Web API with Prometheus metrics,
- analyze performance metrics such as response time and throughput,
- improve the performance of this Web API using your knowledge of queueing theory. 


Introduction
------------

The Web API is provided as a Docker Compose application with Nginx as reverse proxy and a Python Flask application as backend with 4 instances.

```mermaid
graph LR;
  User -- "http ://api:8080" --> Nginx;
  Nginx -- port 5000 --> backend-1;
  Nginx -- port 5000 --> backend-2;
  Nginx -- port 5000 --> backend-3;
  Nginx -- port 5000 --> backend-4;
```


The backend implements two endpoints: `/query1` and `/query2`. The details of these endpoints are not important for this lab.

Previous taffic measurements have shown that `/query1` receives 95% of the total requests and `/query2` only 5%.

> [!IMPORTANT]
> Your goal is to analyze the performance of this Web API under load and to improve the response time.

For this, you will need to:

- instrument the Web API with Prometheus metrics and visualize them in Grafana,
- generate synthetic HTTP traffic,
- analyze the performance metrics using the RED method[^1],
- devise strategies to improve the performance, based on your knowledge of queueing theory,
- adapt the Nginx configuration and the Docker Compose file to improve the performance.

[^1]: [RED method](https://www.brendangregg.com/methodology.html): **R**ate of requests, **E**rrors, **D**uration of requests.


Instrumentation
---------------

In a first step, you will need to add observability to the Web API, in order to measure its performance.

You will use a standard configuration based on Prometheus and Grafana. Prometheus collects the metrics from the Web API, and Grafana visualizes them in a dashboard. You will also need to instrument the Web API code to expose Prometheus metrics.

### Prometheus

- Add a Prometheus service to the `compose.yml` file.
- Expose the Prometheus web interface on port 9090.
- Create a `prometheus.yml` configuration file and mount it as a volume in the Prometheus container under `/etc/prometheus/prometheus.yml`.
  The `scrape_configs` section should contain a job to scrape the metrics from the host `api:8080` using the default metrics path `/metrics`.

### Grafana

- Add a Grafana service to the `compose.yml` file.
- Mount a Docker volume under `/var/lib/grafana` to persist the Grafana data and dashboards.
- Expose the Grafana web interface on port 3000.

### Backend instrumentation

- Modify the `backend/requirements.txt` file to add the `prometheus_client==0.17.1` dependency.
- Modify the `backend/app.py` file to expose Prometheus metrics at the `/metrics` endpoint. You can use the following code snippet:
  ```python
  @app.route('/metrics')
  def metrics():
      """Prometheus metrics endpoint."""
      return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}
  ```
- Instrument the `/query1` and `/query2` endpoints to measure the **request duration** as a [Prometheus gauge](https://prometheus.github.io/client_python/instrumenting/gauge/).  
  The gauge should have the label names `endpoint` with the values such as `query1` and `query2`.

### Test the instrumentation

- Build and run the Docker Compose application.
- Execute several requests to `/query1` and `/query2` endpoints on `http://localhost:8080`. 
- Then, open the Prometheus web interface at `http://localhost:9090` and check that the metric is available.

### Grafana dashboard

- Open the Grafana web interface at `http://localhost:3000` (default credentials are `admin`/`admin`).
- Add Prometheus as a data source (URL: `http://prometheus:9090`).
- Configure a new dashboard that uses the Prometheus metric and displays it as a time series graph.


Traffic generation
------------------

In this lab you will use [locust](https://locust.io/) to generate synthetic HTTP traffic to the Web API. Locust can simulate users with different access patterns. It also provides a nice Web UI to monitor the traffic generation and the response time statistics.

- Install locust on your local machine (not in Docker).
- Create a `locustfile.py` file with the following characteristics:
  - a user class that inherits from `HttpUser`,
  - a constant wait time of 1 second between requests,
  - two tasks: one for `/query1` with a weight of 95 and one for `/query2` with a weight of 5.

This simulates the access pattern described above.

Start locust in the terminal inside the directory where the `locustfile.py` is located.


Analyze performance
-------------------

The goal is to analyze the performance of the Web API under a reasonable load such as 60% of the maximum throughput.

- Using the Locust Web UI, increase the number of users until the "Current RPS" (requests per second) does not increase anymore. This is the maximum throughput of the Web API.
- Set the number of users to reach 60% of this maximum throughput.

Then analyze the application performance using the metrics in Grafana and Locust. What do you observe? Is the performance for both endpoints acceptable?

> [!IMPORTANT]
> Document your observations and conclusions in a file named `Report.md`.


Performance improvement
-----------------------

Based on the previous analysis and your knowledge of queueing theory, improve the performance of the Web API. There are actually two independent effects that you can use to improve the performance.

Implement both improvements, by adapting the Nginx configuration and the Docker compose file.

> [!IMPORTANT]
> Document the improvements and the resulting performance metrics one after the other in `Report.md`.
