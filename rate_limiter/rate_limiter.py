import time
from typing import Dict, Any

class RateLimiter:
    def __init__(self, redis_client, max_requests_per_second: int, block_duration_seconds: int = 300):
        self.redis = redis_client
        self.max_requests_per_second = max_requests_per_second
        self.block_duration_seconds = block_duration_seconds

    def check(self, user_id: str) -> Dict[str, Any]:
        block_key = f'block:{user_id}'
        if self.redis.exists(block_key):
            blocked_until = self.redis.ttl(block_key)
            return {
                'allowed': False,
                'reason': 'currently_blocked',
                'blocked_until_seconds': blocked_until
            }

        current_time = time.time()
        window_start = current_time - 1

        # Remove old requests from the sorted set
        self.redis.zremrangebyscore(user_id, 0, window_start)

        # Add the current request timestamp
        self.redis.zadd(user_id, {current_time: current_time})

        # Get the number of requests in the last second
        request_count = self.redis.zcard(user_id)

        if request_count < self.max_requests_per_second:
            remaining = self.max_requests_per_second - request_count
            return {
                'allowed': True,
                'remaining': remaining,
                'reset_in_seconds': 1.0
            }
        else:
            # Block the user
            self.redis.setex(block_key, self.block_duration_seconds, 1)
            return {
                'allowed': False,
                'reason': 'rate_limit_exceeded',
                'blocked_until_seconds': self.block_duration_seconds
            }