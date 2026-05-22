# Graph Dependency & SoD Checker

**Difficulty:** Hard

## Description
Given a directed graph of roles → permissions and users assigned multiple roles, implement an algorithm that detects segregation-of-duties (SoD) violations: given a set of conflicting permission pairs, list minimal role removals per user to resolve violations.

## Purpose
Segregation of duties is a key internal control in compliance frameworks (SOX, PCI-DSS). Ensuring no single user can both approve and execute a payment, for example, prevents fraud. This tests **graph traversal**, **set operations**, and **greedy optimization** for minimal role removal.

## Pseudocode
```
function check_sod(role_permissions, user_roles, conflicts):
    violations = {}
    for user, roles in user_roles:
        user_perms = union of role_permissions[r] for r in roles
        for (p1, p2) in conflicts:
            if p1 in user_perms and p2 in user_perms:
                violations[user] = find_minimal_removals(user, roles, role_permissions, conflicts)
    return violations

function find_minimal_removals(user, roles, role_perms, conflicts):
    # Greedy: remove roles that resolve the most conflicts
    removals = []
    remaining_roles = set(roles)
    while has_conflicts(remaining_roles, role_perms, conflicts):
        best_role = role whose removal resolves most conflicts
        removals.append(best_role)
        remaining_roles.remove(best_role)
    return removals
```

## Complexity
- **Time:** O(U × R² × C) for greedy approach
- **Space:** O(U × R + P) for permissions mapping

## Key Concepts
- Graph-based permission modeling
- Set intersection for conflict detection
- Greedy optimization for minimal cover
