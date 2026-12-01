from redis.asyncio import Redis


def create_redis_client(redis_url: str) -> Redis:
    return Redis.from_url(
        redis_url,
        decode_responses=True,
        max_connections=100,
        socket_connect_timeout=1.0,
        socket_timeout=0.1,
        health_check_interval=30,
    )