from dependency_injector import containers, providers
from tornado.httpclient import AsyncHTTPClient

from auction_server.infrastructure.redis import create_redis_client
from auction_server.controllers.auction import AuctionController
from auction_server.auction.evaluator import AuctionEvaluator
from auction_server.models.internal.auction_config import AuctionConfig
from auction_server.repositories.config_repository import ConfigRepository
from auction_server.services.auction import AuctionService


def init_http_client(max_clients: int):
    client = AsyncHTTPClient(
        max_clients=max_clients,
        force_instance=True
    )

    try:
        yield client
    finally:
        client.close()


class Container(containers.DeclarativeContainer):
    config = providers.Configuration()

    redis_client = providers.Singleton(
        create_redis_client,
        redis_url=config.redis.url,
    )

    config_repository = providers.Singleton(
        ConfigRepository,
        redis=redis_client,
    )

    auction_service = providers.Factory(
        AuctionService,
        config_repository=config_repository
    )

    auction_config = providers.Singleton(
        AuctionConfig.model_validate,
        config.auction,
    )

    http_client = providers.Resource(
        init_http_client,
        max_clients=config.http.max_clients.as_int(),
    )

    auction_evaluator = providers.Singleton(
        AuctionEvaluator,
    )

    auction_controller = providers.Singleton(
        AuctionController,
        http_client=http_client,
        evaluator=auction_evaluator,
        config=auction_config,
        auction_service=auction_service,
    )

