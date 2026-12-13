"""
Unit tests for the Forward Chaining Inference Engine and Legal Knowledge Base.
"""

from __future__ import annotations

import sys
from pathlib import Path
import unittest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from inference_engine import ForwardChainingEngine
from legal_kb import CATEGORY_NAMES, FAQS, RULES, get_faqs_dataframe, get_rules_dataframe


class TestForwardChainingEngine(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = ForwardChainingEngine()

    def test_all_eight_categories_present_with_faqs(self) -> None:
        expected = {
            "Constitutional Law",
            "Criminal Law",
            "Cybercrime and Cybersecurity Law",
            "Consumer Protection",
            "Women's Rights",
            "Labour Law",
            "Property Law",
            "Family Law",
        }
        self.assertEqual(set(CATEGORY_NAMES), expected)
        df = get_faqs_dataframe()
        self.assertEqual(len(df), len(FAQS))
        for cat in expected:
            self.assertGreaterEqual(len(df[df["category"] == cat]), 5)

    def test_cyber_financial_fraud_multi_hop_chaining(self) -> None:
        query = (
            "I received an online financial scam link and money was transferred "
            "without authorization from my bank account just minutes ago."
        )
        res = self.engine.infer(query)
        self.assertEqual(res.primary_category, "Cybercrime and Cybersecurity Law")
        fired_ids = [r.id for r in res.fired_rules]
        self.assertIn("R-CYB-01", fired_ids)
        self.assertIn("R-CYB-02", fired_ids)
        self.assertIn("R-CYB-06", fired_ids)
        self.assertIn("possible_cyber_financial_fraud", res.final_working_memory)
        self.assertIn("golden_hour_freeze_protocol", res.final_working_memory)
        self.assertGreaterEqual(len(res.steps), 3)

    def test_criminal_fir_refusal_rule(self) -> None:
        query = "My laptop was stolen in a theft and the police refused to register an FIR."
        res = self.engine.infer(query)
        self.assertEqual(res.primary_category, "Criminal Law")
        fired_ids = [r.id for r in res.fired_rules]
        self.assertIn("R-CRM-01", fired_ids)
        self.assertIn("fir_escalation_required", res.final_working_memory)

    def test_consumer_defective_refund_refusal(self) -> None:
        query = "I bought a defective phone online and the seller refused refund and denied warranty."
        res = self.engine.infer(query)
        self.assertEqual(res.primary_category, "Consumer Protection")
        self.assertIn("R-CON-01", [r.id for r in res.fired_rules])

    def test_labour_unpaid_salary(self) -> None:
        query = "My employer fired me without notice period and withheld my unpaid salary."
        res = self.engine.infer(query)
        self.assertEqual(res.primary_category, "Labour Law")
        fired_ids = [r.id for r in res.fired_rules]
        self.assertIn("R-LAB-01", fired_ids)
        self.assertIn("R-LAB-02", fired_ids)

    def test_property_illegal_eviction(self) -> None:
        query = "My landlord cut electricity to force eviction and is holding my security deposit."
        res = self.engine.infer(query)
        self.assertEqual(res.primary_category, "Property Law")
        fired_ids = [r.id for r in res.fired_rules]
        self.assertIn("R-PRP-01", fired_ids)
        self.assertIn("R-PRP-02", fired_ids)

    def test_womens_rights_domestic_violence_chain(self) -> None:
        query = "Facing domestic violence and economic abuse from spouse."
        res = self.engine.infer(query)
        self.assertEqual(res.primary_category, "Women's Rights")
        fired_ids = [r.id for r in res.fired_rules]
        self.assertIn("R-WOM-02", fired_ids)
        self.assertIn("R-WOM-04", fired_ids)

    def test_family_law_custody_chain(self) -> None:
        query = "Going through divorce and worried about child custody and visitation."
        res = self.engine.infer(query)
        self.assertEqual(res.primary_category, "Family Law")
        fired_ids = [r.id for r in res.fired_rules]
        self.assertIn("R-FAM-01", fired_ids)
        self.assertIn("R-FAM-03", fired_ids)

    def test_constitutional_law_writ_chain(self) -> None:
        query = "A government official issued an arbitrary order that violated my fundamental right to privacy."
        res = self.engine.infer(query)
        self.assertEqual(res.primary_category, "Constitutional Law")
        self.assertIn("R-CON-01", [r.id for r in res.fired_rules])

    def test_rules_dataframe_shape(self) -> None:
        rdf = get_rules_dataframe()
        self.assertEqual(len(rdf), len(RULES))
        self.assertIn("Statement", rdf.columns)


if __name__ == "__main__":
    unittest.main()
