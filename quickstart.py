"""Runnable quickstart for the RAF Score API.

Usage:
    pip install -r requirements.txt
    export RAF_API_KEY=your_api_key_here
    python quickstart.py
"""

import json
import os
import sys

from raf_client import API_KEY_ENV, SIGNUP_URL, RafClient


def main():
    if not os.environ.get(API_KEY_ENV):
        print(
            f"No API key found.\n"
            f"  1. Get a key: {SIGNUP_URL}\n"
            f"  2. Set it:    export {API_KEY_ENV}=your_api_key_here\n"
            f"  3. Re-run:    python quickstart.py"
        )
        return 1

    # Request body verbatim from the official API docs' own example.
    # The HCC_Codes are the docs' example ICD-10 codes -- not PHI.
    body = {
        "model": "CMS-HCC-V28 Continuing Enrollee",
        "factor": "Community NonDual Aged",
        "age": 66,
        "gender": "MALE",
        "HCC_Codes": ["E119", "C61", "N1832", "I509", "J449"],
    }

    client = RafClient()
    result = client.score(body)

    # Print the full raw JSON response (verified-live shape includes
    # "score", "status", "score_cnt", and "api_usage_log_id").
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
