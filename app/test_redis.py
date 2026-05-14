from app.redis_client import redis_client

redis_client.set("name", "john")

data = redis_client.get("name")

print(data)