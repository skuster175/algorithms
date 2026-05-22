"""Explainability Summary — feature attribution analysis service."""
import statistics
from dataclasses import dataclass


@dataclass
class FeatureAttribution:
    feature: str
    weight: float


@dataclass
class CounterfactualSuggestion:
    feature: str
    direction: str  # "increase" or "decrease"
    current_weight: float


class ExplainabilityService:
    """Service for computing feature explainability metrics."""

    def __init__(self) -> None:
        self._decisions: dict[str, list[FeatureAttribution]] = {}

    def add_decision(self, decision_id: str, features: list[tuple[str, float]]) -> None:
        """Add a decision with its feature attributions.

        Args:
            decision_id: Unique decision identifier.
            features: List of (feature_name, weight) tuples.
        """
        self._decisions[decision_id] = [
            FeatureAttribution(f, w) for f, w in features
        ]

    def overall_importance(self, feature_name: str) -> float:
        """Compute average absolute weight of a feature across all decisions.

        Args:
            feature_name: Name of the feature.

        Returns:
            Average absolute weight, or 0.0 if feature not found.
        """
        weights = [
            abs(attr.weight)
            for attrs in self._decisions.values()
            for attr in attrs
            if attr.feature == feature_name
        ]
        if not weights:
            return 0.0
        return statistics.mean(weights)

    def median_contribution(self, feature_name: str) -> float:
        """Compute median weight of a feature across all decisions.

        Args:
            feature_name: Name of the feature.

        Returns:
            Median weight, or 0.0 if feature not found.
        """
        weights = [
            attr.weight
            for attrs in self._decisions.values()
            for attr in attrs
            if attr.feature == feature_name
        ]
        if not weights:
            return 0.0
        return statistics.median(weights)

    def counterfactual_top3(self, decision_id: str) -> list[CounterfactualSuggestion]:
        """Suggest top 3 features to change to flip a decision.

        Uses a simple heuristic: the features with the highest absolute weight
        have the most impact. To flip, decrease features with positive weight
        and increase those with negative weight.

        Args:
            decision_id: The decision to explain.

        Returns:
            List of up to 3 CounterfactualSuggestion objects.
        """
        if decision_id not in self._decisions:
            return []

        attrs = self._decisions[decision_id]
        sorted_attrs = sorted(attrs, key=lambda a: abs(a.weight), reverse=True)

        suggestions = []
        for attr in sorted_attrs[:3]:
            direction = "decrease" if attr.weight > 0 else "increase"
            suggestions.append(
                CounterfactualSuggestion(attr.feature, direction, attr.weight)
            )
        return suggestions
