"""
Forward Chaining Inference Engine for the Legal FAQ Advisory System.

Implements a genuine data-driven (forward chaining) rule-based expert system:
1. Extract atomic facts from user query (plus optional explicit selected facts).
2. Seed Working Memory with initial facts.
3. Iteratively evaluate IF-THEN rules against Working Memory:
   - Conflict resolution by rule priority & specificity.
   - Fire matching unfired rules, adding derived facts into Working Memory.
   - Record every cycle & rule firing in a transparent trace log.
4. Halt when a fixed point is reached (no additional rules can fire).
5. Rank primary legal category, matched FAQs, and synthesized guidance.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import re
from typing import Dict, List, Optional, Set, Tuple

from legal_kb import FAQS, FACT_LEXICON, RULES, InferenceRule


@dataclass
class ExtractedFact:
    """Represents a fact detected from natural-language text or manual selection."""

    fact_id: str
    label: str
    category_hint: str
    matched_keywords: List[str] = field(default_factory=list)
    source: str = "nlp_keyword"  # 'nlp_keyword' or 'manual_fact'


@dataclass
class InferenceStep:
    """Single execution step in the Forward Chaining trace."""

    step_number: int
    cycle: int
    rule_id: str
    rule_name: str
    category: str
    if_then_statement: str
    matched_conditions: List[str]
    newly_derived_facts: List[str]
    working_memory_before: List[str]
    working_memory_after: List[str]
    conclusion: str
    legal_basis: str
    guidance: List[str]


@dataclass
class InferenceResult:
    """Complete output returned by the Forward Chaining Inference Engine."""

    query: str
    extracted_facts: List[ExtractedFact]
    initial_working_memory: List[str]
    final_working_memory: List[str]
    steps: List[InferenceStep]
    fired_rules: List[InferenceRule]
    primary_category: str
    category_scores: Dict[str, int]
    matched_faqs: List[Dict]
    matched_keywords: List[str]
    summary_conclusion: str
    consolidated_guidance: List[str]
    used_fallback: bool = False


class ForwardChainingEngine:
    """Rule-based Forward Chaining Inference Engine for legal advisory reasoning."""

    def __init__(
        self,
        rules: Optional[List[InferenceRule]] = None,
        fact_lexicon: Optional[Dict[str, Dict]] = None,
        faqs: Optional[List[Dict]] = None,
    ) -> None:
        self.rules: List[InferenceRule] = rules if rules is not None else RULES
        self.fact_lexicon: Dict[str, Dict] = (
            fact_lexicon if fact_lexicon is not None else FACT_LEXICON
        )
        self.faqs: List[Dict] = faqs if faqs is not None else FAQS

    @staticmethod
    def _normalize_text(text: str) -> str:
        cleaned = re.sub(r"[^a-z0-9\s'-]", " ", text.lower())
        return re.sub(r"\s+", " ", cleaned).strip()

    def extract_facts(
        self,
        query: str,
        explicit_facts: Optional[List[str]] = None,
    ) -> List[ExtractedFact]:
        """Identify relevant legal keywords and map them to atomic Working Memory facts."""
        normalized = self._normalize_text(query)
        found: Dict[str, ExtractedFact] = {}

        for fact_id, meta in self.fact_lexicon.items():
            hits: List[str] = []
            for trigger in meta.get("triggers", []):
                t_norm = trigger.lower().strip()
                # Match whole phrase or prefix-stem when trigger ends abruptly (e.g. 'impersonat')
                if " " in t_norm:
                    if t_norm in normalized:
                        hits.append(trigger)
                else:
                    pattern = rf"\b{re.escape(t_norm)}[a-z]*\b"
                    if re.search(pattern, normalized):
                        hits.append(trigger)

            if hits:
                found[fact_id] = ExtractedFact(
                    fact_id=fact_id,
                    label=meta["label"],
                    category_hint=meta["category"],
                    matched_keywords=sorted(set(hits)),
                    source="nlp_keyword",
                )

        # Light contextual heuristics for common conversational phrasing
        if (
            "scam" in normalized or "fraud" in normalized or "phishing" in normalized
        ) and any(w in normalized for w in ["money", "amount", "rs", "rupees", "usd", "account", "upi", "bank"]):
            if "online_financial_scam" not in found and any(
                w in normalized for w in ["online", "upi", "link", "app", "website", "net banking", "otp", "cyber"]
            ):
                meta = self.fact_lexicon["online_financial_scam"]
                found["online_financial_scam"] = ExtractedFact(
                    fact_id="online_financial_scam",
                    label=meta["label"],
                    category_hint=meta["category"],
                    matched_keywords=["online + scam/fraud context"],
                    source="nlp_keyword",
                )
            if "unauthorized_money_transfer" not in found and any(
                w in normalized for w in ["deducted", "debited", "transferred", "lost", "stolen", "unauthorized", "without consent", "without permission"]
            ):
                meta = self.fact_lexicon["unauthorized_money_transfer"]
                found["unauthorized_money_transfer"] = ExtractedFact(
                    fact_id="unauthorized_money_transfer",
                    label=meta["label"],
                    category_hint=meta["category"],
                    matched_keywords=["unauthorized money deduction context"],
                    source="nlp_keyword",
                )

        if explicit_facts:
            for fact_id in explicit_facts:
                if fact_id in self.fact_lexicon and fact_id not in found:
                    meta = self.fact_lexicon[fact_id]
                    found[fact_id] = ExtractedFact(
                        fact_id=fact_id,
                        label=meta["label"],
                        category_hint=meta["category"],
                        matched_keywords=["manually selected fact"],
                        source="manual_fact",
                    )

        return list(found.values())

    @staticmethod
    def _rule_matches(rule: InferenceRule, working_memory: Set[str]) -> Tuple[bool, List[str]]:
        """Check whether a rule's IF conditions hold in current Working Memory."""
        if not rule.conditions_all and not rule.conditions_any:
            return False, []

        all_ok = all(cond in working_memory for cond in rule.conditions_all)
        if not all_ok:
            return False, []

        matched = list(rule.conditions_all)
        if rule.conditions_any:
            any_hits = [cond for cond in rule.conditions_any if cond in working_memory]
            if not any_hits:
                return False, []
            matched.extend(any_hits)

        return True, matched

    def match_faqs(
        self,
        query: str,
        fired_rules: List[InferenceRule],
        primary_category: str,
        top_k: int = 4,
    ) -> Tuple[List[Dict], List[str]]:
        """Rank FAQs by linked rules, keyword overlap, and category relevance."""
        normalized = self._normalize_text(query)
        tokens = {t for t in normalized.split() if len(t) > 2}

        linked_ids: Set[str] = set()
        for r in fired_rules:
            linked_ids.update(r.related_faq_ids)

        scored: List[Tuple[int, Dict]] = []
        matched_kw_global: Set[str] = set()

        for faq in self.faqs:
            score = 0
            if faq["id"] in linked_ids:
                score += 30
            if faq["category"] == primary_category:
                score += 10

            for kw in faq.get("keywords", []):
                kw_l = kw.lower()
                if kw_l in normalized:
                    score += 8
                    matched_kw_global.add(kw)
                else:
                    kw_tokens = set(kw_l.split())
                    overlap = tokens & kw_tokens
                    if overlap:
                        score += 3 * len(overlap)
                        matched_kw_global.update(overlap)

            q_tokens = set(self._normalize_text(faq["question"]).split())
            score += len(tokens & q_tokens)

            if score > 0:
                scored.append((score, faq))

        scored.sort(key=lambda item: item[0], reverse=True)
        return [item[1] for item in scored[:top_k]], sorted(matched_kw_global)

    def infer(
        self,
        query: str,
        explicit_facts: Optional[List[str]] = None,
        category_hint: Optional[str] = None,
    ) -> InferenceResult:
        """
        Execute the Forward Chaining algorithm from initial facts until fixed point.
        """
        extracted = self.extract_facts(query, explicit_facts=explicit_facts)
        working_memory: Set[str] = {ef.fact_id for ef in extracted}
        initial_wm = sorted(working_memory)

        fired_rule_ids: Set[str] = set()
        fired_rules: List[InferenceRule] = []
        steps: List[InferenceStep] = []

        cycle = 0
        step_counter = 0

        # Forward chaining fixed-point loop
        while True:
            cycle += 1
            eligible: List[Tuple[InferenceRule, List[str]]] = []

            for rule in self.rules:
                if rule.id in fired_rule_ids:
                    continue
                ok, matched_conds = self._rule_matches(rule, working_memory)
                if ok:
                    eligible.append((rule, matched_conds))

            if not eligible:
                break

            # Conflict resolution: higher priority first, then higher condition specificity
            eligible.sort(
                key=lambda pair: (
                    pair[0].priority,
                    len(pair[0].conditions_all) + len(pair[0].conditions_any),
                ),
                reverse=True,
            )

            # Fire all eligible rules in priority order if their conditions still hold,
            # allowing newly derived facts in this cycle to trigger subsequent cycles.
            fired_this_cycle = False
            for rule, matched_conds in eligible:
                if rule.id in fired_rule_ids:
                    continue
                wm_before = sorted(working_memory)
                new_facts = [f for f in rule.derived_facts if f not in working_memory]
                working_memory.update(rule.derived_facts)

                fired_rule_ids.add(rule.id)
                fired_rules.append(rule)
                step_counter += 1
                fired_this_cycle = True

                steps.append(
                    InferenceStep(
                        step_number=step_counter,
                        cycle=cycle,
                        rule_id=rule.id,
                        rule_name=rule.name,
                        category=rule.category,
                        if_then_statement=rule.format_if_then(),
                        matched_conditions=matched_conds,
                        newly_derived_facts=new_facts,
                        working_memory_before=wm_before,
                        working_memory_after=sorted(working_memory),
                        conclusion=rule.conclusion,
                        legal_basis=rule.legal_basis,
                        guidance=list(rule.guidance),
                    )
                )

            if not fired_this_cycle:
                break

        # Score categories from fired rules, extracted facts, and FAQ matches
        category_scores: Dict[str, int] = {}
        for ef in extracted:
            category_scores[ef.category_hint] = category_scores.get(ef.category_hint, 0) + 5
        for rule in fired_rules:
            category_scores[rule.category] = (
                category_scores.get(rule.category, 0) + rule.priority // 5 + 10
            )

        used_fallback = False
        if category_scores:
            primary_category = max(category_scores, key=lambda k: category_scores[k])
        elif category_hint and category_hint != "All Categories":
            primary_category = category_hint
            used_fallback = True
        else:
            # Keyword scan over FAQs to guess best category when no explicit rule matched
            faq_candidates, _ = self.match_faqs(query, [], primary_category="", top_k=3)
            if faq_candidates:
                primary_category = faq_candidates[0]["category"]
                category_scores[primary_category] = 5
            else:
                primary_category = "Constitutional Law"
            used_fallback = True

        matched_faqs, faq_kw = self.match_faqs(
            query=query,
            fired_rules=fired_rules,
            primary_category=primary_category,
            top_k=4,
        )

        all_keywords: Set[str] = set(faq_kw)
        for ef in extracted:
            all_keywords.update(ef.matched_keywords)

        # Build consolidated conclusion & unique guidance list
        if fired_rules:
            primary_rule = max(fired_rules, key=lambda r: r.priority)
            summary_conclusion = primary_rule.conclusion
        elif matched_faqs:
            summary_conclusion = (
                f"No strict multi-condition rule fired, so the system matched your query to "
                f"'{primary_category}' via keyword analysis and retrieved the closest FAQ guidance."
            )
        else:
            summary_conclusion = (
                "Your question did not match a specific predefined fact pattern. Please try adding "
                "concrete details (for example: 'unauthorized bank transfer', 'refused refund', "
                "'unpaid salary', or 'landlord withheld deposit') or select facts manually below."
            )

        consolidated_guidance: List[str] = []
        seen_guidance: Set[str] = set()
        for rule in sorted(fired_rules, key=lambda r: r.priority, reverse=True):
            for tip in rule.guidance:
                if tip not in seen_guidance:
                    seen_guidance.add(tip)
                    consolidated_guidance.append(tip)

        if not consolidated_guidance and matched_faqs:
            for tip in matched_faqs[0].get("action_steps", []):
                if tip not in seen_guidance:
                    seen_guidance.add(tip)
                    consolidated_guidance.append(tip)

        return InferenceResult(
            query=query,
            extracted_facts=extracted,
            initial_working_memory=initial_wm,
            final_working_memory=sorted(working_memory),
            steps=steps,
            fired_rules=fired_rules,
            primary_category=primary_category,
            category_scores=category_scores,
            matched_faqs=matched_faqs,
            matched_keywords=sorted(all_keywords),
            summary_conclusion=summary_conclusion,
            consolidated_guidance=consolidated_guidance,
            used_fallback=used_fallback,
        )
