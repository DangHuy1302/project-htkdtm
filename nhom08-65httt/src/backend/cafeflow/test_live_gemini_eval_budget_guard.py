from unittest.mock import MagicMock, patch

from django.test import SimpleTestCase

from cafeflow.ai_eval_runner import BudgetExceededError, BudgetTracker, EvalBudgetPolicy
from cafeflow.live_gemini_eval import _call_gemini_case


class LiveGeminiEvalBudgetGuardTests(SimpleTestCase):
    def test_budget_tracker_blocks_retries_when_max_requests_reached(self):
        tracker = BudgetTracker(
            EvalBudgetPolicy(
                max_cases=1,
                max_requests=1,
                max_cost_amount=None,
                allow_unknown_cost=True,
            )
        )
        case = {
            "id": "DEV-TEST",
            "eligible_for_gemini": True,
            "title": "Coffee export update",
            "content_excerpt": "Robusta shipments increased by 5%.",
        }
        mock_resp = MagicMock()
        mock_resp.status_code = 429

        with patch("cafeflow.live_gemini_eval.requests.post", return_value=mock_resp) as mock_post:
            with patch("cafeflow.live_gemini_eval.time.sleep"):
                with self.assertRaises(BudgetExceededError):
                    _call_gemini_case(
                        case,
                        model="gemini-3.5-flash-lite",
                        api_key="dummy-test-key",
                        max_retries=2,
                        budget_tracker=tracker,
                    )
        self.assertEqual(mock_post.call_count, 1)
        self.assertEqual(tracker.requests_used, 1)
