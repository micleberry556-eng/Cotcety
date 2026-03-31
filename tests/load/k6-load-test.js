import http from "k6/http";
import { check, sleep } from "k6";
import { Rate } from "k6/metrics";
const BASE_URL = __ENV.BASE_URL || "http://localhost:8000";
const errorRate = new Rate("errors");
export const options = {
  stages: [{ duration: "1m", target: 100 }, { duration: "3m", target: 500 }, { duration: "5m", target: 1000 },
           { duration: "5m", target: 2500 }, { duration: "5m", target: 5000 }, { duration: "3m", target: 5000 }, { duration: "2m", target: 0 }],
  thresholds: { http_req_duration: ["p(95)<2000"], http_req_failed: ["rate<0.05"] },
};
export default function () {
  const health = http.get(`${BASE_URL}/health`);
  check(health, { "health 200": (r) => r.status === 200 });
  errorRate.add(health.status !== 200);
  const login = http.post(`${BASE_URL}/api/v1/auth/login`, JSON.stringify({ login: `test_${__VU}@test.com`, password: "TestPass123!" }), { headers: { "Content-Type": "application/json" } });
  if (login.status === 200) {
    const token = JSON.parse(login.body).access_token;
    const headers = { headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" } };
    const feed = http.get(`${BASE_URL}/api/v1/posts/feed`, headers);
    check(feed, { "feed 200": (r) => r.status === 200 });
    http.get(`${BASE_URL}/api/v1/users/me`, headers);
    http.get(`${BASE_URL}/api/v1/groups/`, headers);
  }
  sleep(Math.random() * 3 + 1);
}
