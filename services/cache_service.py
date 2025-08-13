import redis
import json

class CacheService:
	def __init__(self):
		self.client = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

	def get(self, key):
		data = self.client.get(key)
		return json.loads(data) if data else None

	def set(self, key, value, ttl=300):
		self.client.set(key, json.dumps(value), ex=ttl)

cache = CacheService()
