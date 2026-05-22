# Explainability Summary

**Difficulty:** Hard

## Description
Given model feature attributions for many decisions `(decisionId, [(feature, weight)])`, implement a service to compute for a given feature:
1. **Overall importance:** average absolute weight across all decisions
2. **Median contribution:** median weight value
3. **Counterfactual suggestion heuristic:** simple rule-based list of top 3 features to change to flip a decision

## Purpose
Model explainability (XAI) is critical for regulatory compliance, especially in lending, insurance, and risk scoring. This problem tests **aggregation over nested data**, **statistical computation**, and **rule-based heuristic design** — skills needed when building explanation layers around ML models.

## Pseudocode
```
class ExplainabilityService:
    init():
        self.decisions = []

    add_decision(decision_id, features):
        self.decisions.append((decision_id, features))

    overall_importance(feature_name):
        weights = [abs(w) for (did, feats) in decisions for (f, w) in feats if f == feature_name]
        return mean(weights)

    median_contribution(feature_name):
        weights = sorted([w for (did, feats) in decisions for (f, w) in feats if f == feature_name])
        return median(weights)

    counterfactual_top3(decision_id):
        features = get features for decision_id
        # Sort by absolute weight descending
        # Top 3 features with highest impact are the ones to change
        sorted_feats = sort features by abs(weight) descending
        return [(f, "decrease" if w > 0 else "increase") for f, w in sorted_feats[:3]]
```

## Complexity
- **Time:** O(n × f) for importance/median, O(f log f) for counterfactual
- **Space:** O(n × f) for storing all decisions

## Key Concepts
- Feature attribution aggregation
- Statistical measures (mean, median)
- Rule-based counterfactual explanation
