from os import getenv
from pathlib import Path

from tornado.web import Application
from tornado.ioloop import IOLoop

from auction_server.handlers.auction import AuctionHandler
from auction_server.container import Container


CONFIG_DIR = Path(__file__).resolve().parent / "config"


def main():

    loop = IOLoop.current()

    container = Container()

    container.config.redis.url.from_env(
        "REDIS_URL",
        default="redis://localhost:6379/0"
    )

    container.config.from_yaml(
        str(CONFIG_DIR / "settings.yaml")
    )

    container.init_resources()

    try:
        controller = container.auction_controller()

        debug = getenv("DEBUG", "false").lower() == "true"

        app = Application(
            [
                (
                    r"/openrtb2/auction",
                    AuctionHandler,
                    {"controller": controller}
                )
            ],
            debug=debug,
            autoreload=debug,
        )

        app.listen(
            container.config.server.port.as_int()()
        )
        loop.start()
    finally:
        container.shutdown_resources()
        loop.run_sync(container.redis_client().aclose)


if __name__ == "__main__":
    main()
