from locust import HttpUser, constant, task


class ApiUser(HttpUser):
    host = "http://localhost:8080"
    wait_time = constant(1)

    @task(95)
    def query1(self):
        self.client.get("/query1")

    @task(5)
    def query2(self):
        self.client.get("/query2")

