from datetime import date
from pathlib import Path
import sys
import unittest

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from briefing_builder import Signal, build_markdown, infer_funds, sort_signals


class BriefingBuilderTests(unittest.TestCase):
    def test_sort_signals_prioritizes_importance_then_type(self):
        lower = Signal(
            title="Lower",
            source_name="Source",
            url="https://example.com/lower",
            published_date=date(2026, 1, 1),
            summary="Less urgent",
            fund_tags=("Forecasting",),
            signal_type="media",
            importance=3,
            confidence="Medium",
            support="Example",
            recommended_action="Watch",
        )
        higher = Signal(
            title="Higher",
            source_name="Source",
            url="https://example.com/higher",
            published_date=date(2026, 1, 1),
            summary="More urgent",
            fund_tags=("Forecasting",),
            signal_type="decision",
            importance=4,
            confidence="Medium",
            support="Example",
            recommended_action="Review",
        )

        self.assertEqual(sort_signals([lower, higher])[0].title, "Higher")

    def test_infer_funds_finds_ai_and_forecasting_language(self):
        funds = infer_funds("AI governance update with forecast implications")

        self.assertIn("Navigating Transformative AI", funds)
        self.assertIn("Forecasting", funds)

    def test_build_markdown_includes_calibration_and_follow_up(self):
        signal = Signal(
            title="Reasoning Transparency",
            source_name="Coefficient Giving",
            url="https://example.com",
            published_date=date(2026, 1, 1),
            summary="Confidence and support fields make claims easier to evaluate.",
            fund_tags=("Forecasting",),
            signal_type="operations",
            importance=4,
            confidence="High",
            support="Public method note",
            recommended_action="Use the template for weekly notes.",
        )

        briefing = build_markdown([signal], date(2026, 7, 7))

        self.assertIn("Calibration note", briefing)
        self.assertIn("Use the template for weekly notes.", briefing)
        self.assertIn("Reasoning Transparency", briefing)


if __name__ == "__main__":
    unittest.main()
