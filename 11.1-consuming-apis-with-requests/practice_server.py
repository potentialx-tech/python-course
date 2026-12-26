# Practice weather API: it runs on your computer, no internet needed.
# Start it in a separate terminal and leave it running:
#     python3 practice_server.py
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

# city: (temperature, sky, humidity)
WEATHER = {
    "Monterrey": (31, "sunny", 40),
    "Bogotá": (14, "cloudy", 78),
    "Mexico City": (22, "clear", 35),
    "Lima": (19, "cloudy", 82),
}
# city: [(day, temperature, sky), ...] for the next three days
FORECAST = {
    "Monterrey": [("Monday", 32, "sunny"), ("Tuesday", 30, "cloudy"),
                  ("Wednesday", 27, "rain")],
    "Bogotá": [("Monday", 15, "rain"), ("Tuesday", 14, "cloudy"),
               ("Wednesday", 16, "sunny")],
    "Mexico City": [("Monday", 23, "sunny"), ("Tuesday", 21, "rain"),
                    ("Wednesday", 22, "cloudy")],
    "Lima": [("Monday", 19, "cloudy"), ("Tuesday", 20, "cloudy"),
             ("Wednesday", 21, "sunny")],
}


class API(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        city = parse_qs(url.query).get("city", [""])[0]
        if url.path == "/weather" and city in WEATHER:
            temperature, sky, humidity = WEATHER[city]
            self.respond(200, {"city": city, "temperature": temperature,
                               "sky": sky, "humidity": humidity})
        elif url.path == "/forecast" and city in FORECAST:
            days = [{"day": d, "temperature": t, "sky": s}
                    for d, t, s in FORECAST[city]]
            self.respond(200, {"city": city, "days": days})
        else:
            self.respond(404, {"error": "City or route not found"})

    def respond(self, code, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass  # no log: keeps the terminal clean


if __name__ == "__main__":
    print("Practice API at http://localhost:8000  (Ctrl+C to quit)")
    HTTPServer(("localhost", 8000), API).serve_forever()
