import redis, json, time, os

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
SLEEP = float(os.getenv("SLEEP", "1"))

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0)

def main():
    while True:
        item = r.brpop("items", timeout=5)
        if item:
            data = json.loads(item[1])
            print("Processed", data["id"], data["payload"])
        else:
            time.sleep(SLEEP)

if __name__ == "__main__":
    main()
