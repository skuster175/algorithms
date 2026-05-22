"""Tests for Explainability Summary."""
import pytest
from solution import ExplainabilityService


def test_overall_importance():
    svc = ExplainabilityService()
    svc.add_decision("d1", [("income", 0.5), ("age", -0.3)])
    svc.add_decision("d2", [("income", -0.7), ("age", 0.1)])
    assert svc.overall_importance("income") == pytest.approx(0.6)
    assert svc.overall_importance("age") == pytest.approx(0.2)


def test_overall_importance_missing():
    svc = ExplainabilityService()
    svc.add_decision("d1", [("income", 0.5)])
    assert svc.overall_importance("missing_feature") == 0.0


def test_median_contribution():
    svc = ExplainabilityService()
    svc.add_decision("d1", [("income", 0.5)])
    svc.add_decision("d2", [("income", 0.3)])
    svc.add_decision("d3", [("income", 0.7)])
    assert svc.median_contribution("income") == pytest.approx(0.5)


def test_median_even_count():
    svc = ExplainabilityService()
    svc.add_decision("d1", [("x", 1.0)])
    svc.add_decision("d2", [("x", 3.0)])
    assert svc.median_contribution("x") == pytest.approx(2.0)


def test_counterfactual_top3():
    svc = ExplainabilityService()
    svc.add_decision("d1", [
        ("income", 0.8),
        ("age", -0.6),
        ("credit", 0.4),
        ("location", -0.1),
    ])
    suggestions = svc.counterfactual_top3("d1")
    assert len(suggestions) == 3
    assert suggestions[0].feature == "income"
    assert suggestions[0].direction == "decrease"
    assert suggestions[1].feature == "age"
    assert suggestions[1].direction == "increase"


def test_counterfactual_missing_decision():
    svc = ExplainabilityService()
    assert svc.counterfactual_top3("nonexistent") == []


def test_few_features():
    svc = ExplainabilityService()
    svc.add_decision("d1", [("income", 0.5)])
    suggestions = svc.counterfactual_top3("d1")
    assert len(suggestions) == 1
