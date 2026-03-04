from fastapi import FastAPI, HTTPException
import redis
from config import settings

app = FastAPI(title="Resilient Backend")

# Initialize Redis client
redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    socket_connect_timeout=1,  # Fail fast
    decode_responses=True
)

@app.get("/health")
async def health_check():
    try:
        # Simple PING to Redis
        if redis_client.ping():
            return {"status": "ok", "redis": "online"}
        else:
            raise Exception("Redis PING failed")
    except Exception as e:
        # If Redis is unavailable, return 503
        raise HTTPException(
            status_code=503,
            detail=f"Service Unavailable: Redis is offline. Error: {str(e)}"
        )

@app.get("/")
async def root():
    return {"message": "Welcome to the Resilient Backend!"}
