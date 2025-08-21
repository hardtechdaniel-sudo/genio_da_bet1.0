import requests

BASE_URL = "http://127.0.0.1:5000"

def test_health():
    r = requests.get(f"{BASE_URL}/health")
    print("📡 /health:", r.status_code, r.json())

def test_leagues():
    r = requests.get(f"{BASE_URL}/leagues")
    print("📡 /leagues:", r.status_code, r.json())

def test_predict():
    payload = {
        "team1": "Flamengo",
        "team2": "Palmeiras"
    }
    r = requests.post(f"{BASE_URL}/predict", json=payload)
    print("📡 /predict:", r.status_code, r.json())

def test_analyze():
    payload = {
        "games": [
            {"team1": "Corinthians", "team2": "São Paulo"},
            {"team1": "Grêmio", "team2": "Internacional"}
        ]
    }
    r = requests.post(f"{BASE_URL}/analyze", json=payload)
    print("📡 /analyze:", r.status_code, r.json())

if __name__ == "__main__":
    print("🚀 Testando API do Gênio da Bet...\n")
    test_health()
    test_leagues()
    test_predict()
    test_analyze()
