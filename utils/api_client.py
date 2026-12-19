import logging
import requests

from config import BASE_URL, TIMEOUT


logger = logging.getLogger(__name__)


class APIClient:

    def request(self, method, endpoint, payload=None):

        url = f"{BASE_URL}{endpoint}"

        logger.info("Request: %s %s", method, url)

        try:
            response = requests.request(
                method=method,
                url=url,
                json=payload,
                timeout=TIMEOUT
            )

            logger.info(
                "Response: Status=%s | Time=%.3fs",
                response.status_code,
                response.elapsed.total_seconds()
            )

            return response

        except requests.exceptions.RequestException:
            logger.exception(
                "API request failed: %s %s",
                method,
                url
            )
            raise

    def get(self, endpoint):
        return self.request("GET", endpoint)

    def post(self, endpoint, payload):
        return self.request("POST", endpoint, payload)

    def put(self, endpoint, payload):
        return self.request("PUT", endpoint, payload)

    def patch(self, endpoint, payload):
        return self.request("PATCH", endpoint, payload)

    def delete(self, endpoint):
        return self.request("DELETE", endpoint)