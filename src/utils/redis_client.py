import os
from upstash_redis import Redis
from dotenv import load_dotenv

load_dotenv()

def get_redis_client():
    url = os.getenv("UPSTASH_REDIS_REST_URL")
    token = os.getenv("UPSTASH_REDIS_REST_TOKEN")
    if not url or not token:
        raise ValueError("Missing Credentials")
    return Redis(url=url, token=token)
