#!/usr/bin/env python3
"""
Main file
"""
import utils.http_session
import utils.session
import redis

import utils.transport
Cache = __import__('exercise').Cache

cache = Cache()

data = b"hello"
key = cache.store(data)
print(key)

local_redis = redis.Redis()
print(local_redis.get(key))
