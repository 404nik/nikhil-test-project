import time
import pytest
import fakeredis
from rate_limiter import RateLimiter

@pytest.fixture
def redis_client():
    return fakeredis.FakeStrictRedis()

@pytest.fixture
def rate_limiter(redis_client):
    return RateLimiter(redis_client, max_requests_per_second=5)

def test_under_threshold_allow(rate_limiter):
    user_id = 'user1'
    for _ in range(4):
        result = rate_limiter.check(user_id)
        assert result['allowed'] is True
        assert result['remaining'] == 1
        time.sleep(0.2)

def test_at_threshold_block(rate_limiter):
    user_id = 'user2'
    for _ in range(5):
        rate_limiter.check(user_id)
    result = rate_limiter.check(user_id)
    assert result['allowed'] is False
    assert result['reason'] == 'rate_limit_exceeded'

def test_blocked_user_stays_blocked(rate_limiter):
    user_id = 'user3'
    for _ in range(5):
        rate_limiter.check(user_id)
    rate_limiter.check(user_id)  # Block the user
    result = rate_limiter.check(user_id)
    assert result['allowed'] is False
    assert result['reason'] == 'currently_blocked'

    time.sleep(1)  # Wait for block to expire
    result = rate_limiter.check(user_id)
    assert result['allowed'] is True

def test_block_expiry_unblocks(rate_limiter):
    user_id = 'user4'
    for _ in range(5):
        rate_limiter.check(user_id)
    rate_limiter.check(user_id)  # Block the user
    time.sleep(5)  # Wait for block to expire
    result = rate_limiter.check(user_id)
    assert result['allowed'] is True
