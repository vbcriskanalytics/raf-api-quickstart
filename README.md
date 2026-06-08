# raf-api-quickstart

A minimal, runnable Python example for calling the RAF Score API to compute a member's risk adjustment factor.

## Get an API key

Sign up and get a key at the [RAF Score API](https://www.rafscorecalculator.com/raf-score-api?utm_source=github&utm_medium=referral&utm_campaign=rsc-lb-2026&utm_content=p01) page.

## Quickstart

```bash
pip install -r requirements.txt
export RAF_API_KEY=your_api_key_here
python quickstart.py
```

If `RAF_API_KEY` is not set, `quickstart.py` prints a friendly message pointing you to the sign-up URL.

## Request / response

- **Endpoint:** `POST https://restapi.npidataservices.com/raf/api/v1/getScore`
- **Auth:** custom HTTP header `ApiKey: <key>` (no `Bearer` prefix)
- **Content type:** `Content-Type: application/json`
- **Accept:** `accept: application/json`

**Request body** (verbatim from the API docs' own example; the `HCC_Codes` are ICD-10 codes **without dots** and are the docs' example codes — not PHI):

```json
{
  "model": "CMS-HCC-V28 Continuing Enrollee",
  "factor": "Community NonDual Aged",
  "age": 66,
  "gender": "MALE",
  "HCC_Codes": ["E119", "C61", "N1832", "I509", "J449"]
}
```

Fields: `model` (descriptive model string), `factor` (enrollee/factor type string), `age` (int), `gender` (`"MALE"` | `"FEMALE"`), `HCC_Codes` (array of ICD-10 codes without dots).

**Response** — verified live `200` response. `quickstart.py` prints the full raw JSON response:

```json
{
  "api_usage_log_id": 439229,
  "score": {
    "Demographic": {
      "Age and Gender": { "MA_Payment": 3453.58, "RAF_Score": 0.332 }
    },
    "Diagnosis": {
      "HCC 226": { "MA_Payment": 3744.84, "RAF_Score": 0.36 },
      "HCC 23": { "MA_Payment": 1934.84, "RAF_Score": 0.186 },
      "HCC 280": { "MA_Payment": 3318.35, "RAF_Score": 0.319 },
      "HCC 328": { "MA_Payment": "1321.10", "RAF_Score": 0.127 },
      "HCC 38": { "MA_Payment": 1726.79, "RAF_Score": 0.166 },
      "HCC Count": { "Count": 5, "MA_Payment": 520.12, "RAF_Score": 0.05 }
    },
    "Disease Interaction": {
      "DIABETES_HF": { "MA_Payment": 1165.06, "RAF_Score": 0.112 },
      "HF_CHR_LUNG": { "MA_Payment": 811.38, "RAF_Score": 0.078 },
      "HF_KIDNEY": { "MA_Payment": 1830.81, "RAF_Score": 0.176 }
    },
    "Total": {
      "Grand Total": { "MA_Payment": 19826.87, "RAF_Score": 1.906 },
      "MA_Adjusted": { "MA_Payment": 17485.55, "RAF_Score": 1.681 },
      "Normalized": { "MA_Payment": 18581.88, "RAF_Score": 1.786 }
    }
  },
  "score_cnt": 9,
  "status": "success"
}
```

## Learn more

For background on the methodology, see [how a RAF score is calculated](https://www.rafscorecalculator.com/what-is-raf-score?utm_source=github&utm_medium=referral&utm_campaign=rsc-lb-2026&utm_content=p01) on the RAF Score Calculator site.

---

Maintained by VBC Risk Analytics. Not coding/billing/clinical advice; verify against the current CMS Rate Announcement and the official API docs.
