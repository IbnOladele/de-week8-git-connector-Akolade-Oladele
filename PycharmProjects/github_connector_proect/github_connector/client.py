import os
import requests
import time
from typing import Dict, Any, Optional
from dotenv import load_dotenv, find_dotenv
from config import logger
from .custom_exceptions import GitHubAPIError, ResourceNotFound




class GitHubClient:
    """A resilient client for interacting with the GitHub API."""

    def __init__(self) -> None:
        self.base_url = "https://api.github.com"
        self.api_key = os.getenv("GITHUB_API_KEY")
        self.headers = None


        """Initializes the client, loading the API key from environment variables."""
        # TODO: Load API key from env vars and set up base URL

        logger.debug("Initializing GitHub Client")
        logger.info(f"Authenticating to GitHub API with API key {self.api_key}")
        # api_key = os.getenv("GITHUB_API_KEY")
        if not self.api_key:
            logger.error("GITHUB_API_KEY environment variable not set")

    def _get_headers(self) -> Dict[str, str]:
        """Constructs the headers for API requests."""
        # TODO: Construct auth headers
        try:
            headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        except:
            pass

    def get_github_api_response(url, headers=None, timeout=10):
        """Makes a GET request to the GitHub API and returns the full requests.Response object."""
        try:
            logger.info(f"Making GET request to {url}")
            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()  # Raise an exception for HTTP errors (4xx or 5xx)
            logger.info(f"Request to {url} successful (Status: {response.status_code})")
            return response
        except requests.exceptions.HTTPError as http_err:
            logger.error(f"HTTP error occurred: {http_err} - Status Code: {http_err.response.status_code}")
            return http_err.response if http_err.response else None
        except requests.exceptions.ConnectionError as conn_err:
            logger.error(f"Connection error occurred: {conn_err}")
            return None
        except requests.exceptions.Timeout as timeout_err:
            logger.error(f"Request timed out: {timeout_err}")
            return None
        except requests.exceptions.RequestException as req_err:
            logger.error(f"An unexpected request error occurred: {req_err}")
            return None

    def _get_headers(self) -> Dict[str, str]:
        """Constructs the headers for API requests."""
        # TODO: Construct auth headers
        try:
            headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        except:
            pass

    def _make_request(self, method: str, endpoint: str) -> Dict[str, Any]:
        """Makes an API request with automatic retries for rate limits."""
        # TODO: Implement the retry logic here (exponential backoff)
        pass

    def get_repo_details(self, owner: str, repo: str) -> Dict[str, Any]:
        """Fetches details for a specific repository."""
        # TODO: Call _make_request to fetch repo info
