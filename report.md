# Lab web performance

> Then analyze the application performance using the metrics in Grafana and Locust. What do you observe? Is the performance for both endpoints acceptable?

I have done many trials and error and at the end where it stabilize and didn't go up and down was at 200 concurrent users, if there was more user the RPS will go up and down between 140 and 180 and at 200 users it stabilized at around ~150 RPS.

Greater the response time was catastrophic and the 200 users is where it is in equilibrium, good RPS and good response time.

> Implement both improvements, by adapting the Nginx configuration and the Docker compose file.

The first one is to increase the `worker_connections` to a bigger one, here 4096.

This one allowed to have more users as more users could connect at the same time, in our case when before I increased at 600 users the application was getting errors, now at 600 it didn't get anyone, the response time did also increase. Here we basically increased the size of the queue, the E[N].

The other solution to improve is to increase the worker on python:

```yml
command: ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

Also at 600 users the result is waaaaaaaay better, the RPS is now at around ~450 RPS instead 150 as before, also no error at this level. By increasing the worker we basically decreased the E[T] of the system as now request can be treated faster than before.

Together the result are pretty much the same at 600 users.
