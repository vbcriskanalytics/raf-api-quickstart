"""Unit tests for RafClient. The HTTP call is mocked -- no live key needed."""

import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from raf_client import ENDPOINT_URL, RafClient  # noqa: E402


SAMPLE_BODY = {
    "model": "CMS-HCC-V28 Continuing Enrollee",
    "factor": "Community NonDual Aged",
    "age": 66,
    "gender": "MALE",
    "HCC_Codes": ["E119", "C61", "N1832", "I509", "J449"],
}


class TestRafClient(unittest.TestCase):
    def test_requires_api_key(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                RafClient()

    def test_uses_env_key(self):
        with mock.patch.dict(os.environ, {"RAF_API_KEY": "test-key"}, clear=True):
            client = RafClient()
            self.assertEqual(client.api_key, "test-key")

    @mock.patch("raf_client.requests.post")
    def test_score_posts_and_returns_json(self, mock_post):
        # Verified-live V28 response shape.
        fake_json = {
            "api_usage_log_id": 439229,
            "score": {
                "Demographic": {
                    "Age and Gender": {"MA_Payment": 3453.58, "RAF_Score": 0.332},
                },
                "Diagnosis": {
                    "HCC 226": {"MA_Payment": 3744.84, "RAF_Score": 0.36},
                    "HCC 23": {"MA_Payment": 1934.84, "RAF_Score": 0.186},
                    "HCC 280": {"MA_Payment": 3318.35, "RAF_Score": 0.319},
                    "HCC 328": {"MA_Payment": "1321.10", "RAF_Score": 0.127},
                    "HCC 38": {"MA_Payment": 1726.79, "RAF_Score": 0.166},
                    "HCC Count": {"Count": 5, "MA_Payment": 520.12, "RAF_Score": 0.05},
                },
                "Disease Interaction": {
                    "DIABETES_HF": {"MA_Payment": 1165.06, "RAF_Score": 0.112},
                    "HF_CHR_LUNG": {"MA_Payment": 811.38, "RAF_Score": 0.078},
                    "HF_KIDNEY": {"MA_Payment": 1830.81, "RAF_Score": 0.176},
                },
                "Total": {
                    "Grand Total": {"MA_Payment": 19826.87, "RAF_Score": 1.906},
                    "MA_Adjusted": {"MA_Payment": 17485.55, "RAF_Score": 1.681},
                    "Normalized": {"MA_Payment": 18581.88, "RAF_Score": 1.786},
                },
            },
            "score_cnt": 9,
            "status": "success",
        }
        mock_response = mock.Mock()
        mock_response.json.return_value = fake_json
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response

        client = RafClient(api_key="test-key")
        result = client.score(SAMPLE_BODY)

        self.assertEqual(result, fake_json)
        # V28 value checks.
        self.assertEqual(result["api_usage_log_id"], 439229)
        self.assertEqual(result["status"], "success")
        self.assertEqual(
            result["score"]["Total"]["Grand Total"]["RAF_Score"], 1.906
        )
        self.assertEqual(
            result["score"]["Total"]["MA_Adjusted"]["RAF_Score"], 1.681
        )
        self.assertEqual(
            result["score"]["Total"]["Normalized"]["RAF_Score"], 1.786
        )
        self.assertEqual(
            result["score"]["Diagnosis"]["HCC 328"]["RAF_Score"], 0.127
        )
        mock_post.assert_called_once()
        args, kwargs = mock_post.call_args
        self.assertEqual(args[0], ENDPOINT_URL)
        self.assertEqual(
            ENDPOINT_URL,
            "https://restapi.npidataservices.com/raf/api/v1/getScore",
        )
        self.assertEqual(kwargs["json"]["model"], "CMS-HCC-V28 Continuing Enrollee")
        self.assertEqual(kwargs["json"]["factor"], "Community NonDual Aged")
        self.assertEqual(kwargs["json"]["age"], 66)
        self.assertEqual(kwargs["json"]["gender"], "MALE")
        self.assertEqual(
            kwargs["json"]["HCC_Codes"],
            ["E119", "C61", "N1832", "I509", "J449"],
        )
        self.assertEqual(kwargs["json"], SAMPLE_BODY)
        self.assertEqual(
            kwargs["headers"]["Content-Type"], "application/json"
        )
        self.assertEqual(
            kwargs["headers"]["accept"], "application/json"
        )
        self.assertEqual(kwargs["headers"]["ApiKey"], "test-key")
        self.assertNotIn("Authorization", kwargs["headers"])

    @mock.patch("raf_client.requests.post")
    def test_score_raises_on_non_200(self, mock_post):
        import requests

        mock_response = mock.Mock()
        mock_response.raise_for_status.side_effect = requests.HTTPError("500")
        mock_post.return_value = mock_response

        client = RafClient(api_key="test-key")
        with self.assertRaises(requests.HTTPError):
            client.score(SAMPLE_BODY)


if __name__ == "__main__":
    unittest.main()
