from tornado.web import RequestHandler
import asyncio


class HealthCheckHandler(RequestHandler):
    def get(self):
        self.set_status(200)

        self.finish({
            "status": "healthy"
        })

