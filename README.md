# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.## Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License. # Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.n# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.i# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.k# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.h# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.i# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.l# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.-# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.t# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.e# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.s# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.t# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.-# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.p# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.r# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.o# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.j# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.e# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.c# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.t# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.
# Rate Limiter Module

This module implements a rate limiter backed by Redis. It allows you to limit the number of requests a user can make in a given time frame, helping to prevent abuse and ensure fair usage of resources.

## Features
- Sliding window rate limiting using Redis sorted sets.
- Configurable maximum requests per second.
- Automatic blocking of users who exceed the limit for a specified duration.

## Installation
To use this module, ensure you have Redis installed and running. You can install the required dependencies using pip:

```bash
pip install redis fakeredis
```

## Usage
```python
from rate_limiter import RateLimiter
import redis

# Create a Redis client
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Initialize the rate limiter
rate_limiter = RateLimiter(redis_client, max_requests_per_second=5)

# Check if a user is allowed to make a request
result = rate_limiter.check('user_id')
if result['allowed']:
    print('Request allowed')
else:
    print(f'Request blocked: {result['reason']}')
```

## Testing
To run the tests, use pytest:
```bash
pytest tests/test_rate_limiter.py
```

## License
This project is licensed under the MIT License.