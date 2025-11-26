from locust import HttpUser, task, between
from faker import Faker
import random

fake = Faker()

class APITestUser(HttpUser):
    wait_time = between(1, 3)  # Wait 1-3 seconds between tasks

    # ----------------------
    # GET /posts
    # ----------------------
    @task(2)  # More frequent
    def get_posts(self):
        with self.client.get("/posts", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Failed GET /posts: {response.status_code}")

    # ----------------------
    # POST /posts
    # ----------------------
    @task(1)
    def create_post(self):
        payload = {
            "title": fake.sentence(),
            "body": fake.text(),
            "userId": random.randint(1, 10)
        }
        with self.client.post("/posts", json=payload, catch_response=True) as response:
            if response.status_code == 201:
                response.success()
            else:
                response.failure(f"Failed POST /posts: {response.status_code}")

    # ----------------------
    # PUT /posts/{id}
    # ----------------------
    @task(1)
    def update_post(self):
        post_id = random.randint(1, 100)
        payload = {
            "title": fake.sentence(),
            "body": fake.text(),
            "userId": random.randint(1, 10)
        }
        with self.client.put(f"/posts/{post_id}", json=payload, catch_response=True) as response:
            if response.status_code in [200, 201]:
                response.success()
            else:
                response.failure(f"Failed PUT /posts/{post_id}: {response.status_code}")

    # ----------------------
    # DELETE /posts/{id}
    # ----------------------
    @task(1)
    def delete_post(self):
        post_id = random.randint(1, 100)
        with self.client.delete(f"/posts/{post_id}", catch_response=True) as response:
            if response.status_code in [200, 204]:
                response.success()
            else:
                response.failure(f"Failed DELETE /posts/{post_id}: {response.status_code}")











# locust -f locustfile.py --host https://jsonplaceholder.typicode.com --csv=results
# locust -f locustfile.py --host https://jsonplaceholder.typicode.com --web-port 8090 --csv=results

