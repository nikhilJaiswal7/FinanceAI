import redis
from typing import Any, Optional
from app.core.config import settings
import json
import logging

logger = logging.getLogger(__name__)

class RedisCache:
    """Redis cache client"""
    
    def __init__(self):
        self.redis_client = redis.from_url(settings.redis_url, decode_responses=True)
    
    async def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        try:
            value = self.redis_client.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            logger.error(f"Redis get error: {str(e)}")
            return None
    
    async def set(self, key: str, value: Any, ex: int = 3600) -> bool:
        """Set value in cache with expiration"""
        try:
            self.redis_client.setex(key, ex, json.dumps(value))
            return True
        except Exception as e:
            logger.error(f"Redis set error: {str(e)}")
            return False
    
    async def delete(self, key: str) -> bool:
        """Delete key from cache"""
        try:
            self.redis_client.delete(key)
            return True
        except Exception as e:
            logger.error(f"Redis delete error: {str(e)}")
            return False
    
    async def clear_user_cache(self, user_id: int) -> bool:
        """Clear all cache entries for a user"""
        try:
            pattern = f"user:{user_id}:*"
            keys = self.redis_client.keys(pattern)
            if keys:
                self.redis_client.delete(*keys)
            return True
        except Exception as e:
            logger.error(f"Redis clear user cache error: {str(e)}")
            return False
    
    def close(self):
        """Close Redis connection"""
        self.redis_client.close()

cache = RedisCache()
