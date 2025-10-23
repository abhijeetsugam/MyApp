import requests

def main():
    r = requests.get("https://httpbin.org/get", timeout=10)
    print("Status:", r.status_code)
    print("Origin:", r.json().get("origin"))

if __name__ == "__main__":
    main()
