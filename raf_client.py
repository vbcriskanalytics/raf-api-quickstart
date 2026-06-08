"""Minimal client for the RAF Score API.

VERIFIED-LIVE CONTRACT (confirmed against the live API):
    Endpoint:  POST https://restapi.npidataservices.com/raf/api/v1/getScore
    Headers:   Content-Type: application/json
               accept: application/json
               ApiKey: <RAF_API_KEY>  (custom header, no "Bearer" prefix)
    Request body fields:
        model      -- descriptive model string, e.g.
                      "CMS-HCC-V28 Continuing Enrollee"
        factor     -- enrollee/factor type string, e.g. "Community NonDual Aged"
        age        -- int
        gender     -- "MALE" | "FEMALE"
        HCC_Codes  -- array of ICD-10 codes WITHOUT dots, e.g.
                      ["E119", "C61", "N1832", "I509", "J449"]

Everything API-specific is centralized in this module so adapting to any future
change in the real contract is ideally a one-line fix.
"""

import os

import requests

# Single RAF API endpoint (verified live).
ENDPOINT_URL = "https://restapi.npidataservices.com/raf/api/v1/getScore"

# Where to get an API key.
SIGNUP_URL = "https://www.rafscorecalculator.com/raf-score-api"

# Name of the environment variable holding the API key.
API_KEY_ENV = "RAF_API_KEY"


class RafClient:
    """Small client that posts a request body and returns the parsed JSON."""

    def __init__(self, api_key=None, endpoint_url=ENDPOINT_URL, timeout=30):
        # Never hardcode a key: read it from the environment by default.
        self.api_key = api_key or os.environ.get(API_KEY_ENV)
        if not self.api_key:
            raise ValueError(
                f"No API key found. Set the {API_KEY_ENV} environment variable. "
                f"Get a key at {SIGNUP_URL}"
            )
        self.endpoint_url = endpoint_url
        self.timeout = timeout

    def score(self, body):
        """POST a request body to the RAF Score API and return parsed JSON.

        Args:
            body: dict matching the confirmed request schema, e.g.
                {
                    "model": "CMS-HCC-V28 Continuing Enrollee",
                    "factor": "Community NonDual Aged",
                    "age": 66,
                    "gender": "MALE",
                    "HCC_Codes": ["E119", "C61", "N1832", "I509", "J449"],
                }

        Returns:
            Parsed JSON response (dict).

        Raises:
            requests.HTTPError on non-200 responses.
        """
        headers = {
            "Content-Type": "application/json",
            "accept": "application/json",
            "ApiKey": self.api_key,
        }
        response = requests.post(
            self.endpoint_url,
            json=body,
            headers=headers,
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()
