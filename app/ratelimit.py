import logging

import redis

from .config import settings

log = logging.getLogger(__name__)

client = redis.Redis.from_url(settings.redis_url, socket_connect_timeout=3, socket_timeout=2)


def allow(key: str, limit: int, window_seconds: int = 3600) -> bool:
    """Fixed-window counter. Fails open if Redis is unavailable."""
    redis_key = f"ratelimit:{key}"
    try:
        pipe = client.pipeline()
        pipe.incr(redis_key)
        pipe.expire(redis_key, window_seconds, nx=True)
        count, _ = pipe.execute()
        return count <= limit
    except redis.RedisError:
        log.warning("Redis unavailable; skipping rate limit for %s", key)
        return True


def redis_is_healthy() -> bool:
    try:
        return bool(client.ping())
    except redis.RedisError:
        return False
