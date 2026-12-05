# Lab 4 homework — design for an external service that goes down

Service chosen (weather / maps / news / other approved): **Weather (Open-Meteo)**  Base URL: **https://api.open-meteo.com/v1/forecast**

| Failure | How you simulate it | What your API returns | What the user sees |
|---|---|---|---|
| timeout | transport raises ConnectTimeout | cached value if fresh, otherwise `503 {"error": {"code": "weather_service_unavailable"}}` | "Weather service unavailable, please try again later." |
| 500 from upstream | MockTransport returns 500 | 1 retry, then cached value or `503` | same message as above |
| malformed JSON | MockTransport returns `{}` | treated as upstream failure → cached value or `503` (never a 500) | same message as above |
| rate limited (429) | MockTransport returns 429 | no hammering: 1 retry, then cached value or `503` | same message as above |

Timeout value and why: **3 s** (`WEATHER_TIMEOUT_S`) — a chat answer must not wait longer than a few seconds for an optional extra.
Retries and why: **1** — fixes short network glitches without multiplying load on a failing service.
Cache TTL and why: **600 s** — weather changes slowly; a 10-minute-old value is better than an error.
Tests added (file + names): `tests/test_api.py::test_weather_ok`, `tests/test_api.py::test_weather_down_returns_503`
