"""Graph Dependency & SoD Checker."""


def get_user_permissions(
    user_roles: list[str],
    role_permissions: dict[str, set[str]],
) -> set[str]:
    """Compute the effective permission set for a user's roles."""
    perms: set[str] = set()
    for role in user_roles:
        perms.update(role_permissions.get(role, set()))
    return perms


def find_conflicts(
    user_roles: list[str],
    role_permissions: dict[str, set[str]],
    conflict_pairs: list[tuple[str, str]],
) -> list[tuple[str, str]]:
    """Find all active SoD conflicts for a user."""
    perms = get_user_permissions(user_roles, role_permissions)
    active = []
    for p1, p2 in conflict_pairs:
        if p1 in perms and p2 in perms:
            active.append((p1, p2))
    return active


def count_conflicts_with_roles(
    roles: set[str],
    role_permissions: dict[str, set[str]],
    conflict_pairs: list[tuple[str, str]],
) -> int:
    """Count active conflicts given a set of roles."""
    perms = get_user_permissions(list(roles), role_permissions)
    return sum(1 for p1, p2 in conflict_pairs if p1 in perms and p2 in perms)


def find_minimal_removals(
    user_roles: list[str],
    role_permissions: dict[str, set[str]],
    conflict_pairs: list[tuple[str, str]],
) -> list[str]:
    """Find a minimal set of roles to remove to resolve all SoD conflicts.

    Uses a greedy approach: iteratively remove the role whose removal
    resolves the most conflicts.

    Args:
        user_roles: Roles assigned to the user.
        role_permissions: Mapping of role -> set of permissions.
        conflict_pairs: List of (permission1, permission2) that conflict.

    Returns:
        List of roles to remove.
    """
    remaining = set(user_roles)
    removals: list[str] = []

    while count_conflicts_with_roles(remaining, role_permissions, conflict_pairs) > 0:
        best_role = None
        best_reduction = -1

        current_count = count_conflicts_with_roles(remaining, role_permissions, conflict_pairs)

        for role in remaining:
            trial = remaining - {role}
            trial_count = count_conflicts_with_roles(trial, role_permissions, conflict_pairs)
            reduction = current_count - trial_count
            if reduction > best_reduction:
                best_reduction = reduction
                best_role = role

        if best_role is None or best_reduction <= 0:
            break

        remaining.remove(best_role)
        removals.append(best_role)

    return removals


def check_sod_violations(
    user_roles: dict[str, list[str]],
    role_permissions: dict[str, set[str]],
    conflict_pairs: list[tuple[str, str]],
) -> dict[str, dict]:
    """Check all users for SoD violations and suggest minimal role removals.

    Args:
        user_roles: Mapping of user -> list of assigned roles.
        role_permissions: Mapping of role -> set of permissions.
        conflict_pairs: List of conflicting permission pairs.

    Returns:
        Dict of user -> {violations, suggested_removals} for users with violations.
    """
    results: dict[str, dict] = {}

    for user, roles in user_roles.items():
        conflicts = find_conflicts(roles, role_permissions, conflict_pairs)
        if conflicts:
            removals = find_minimal_removals(roles, role_permissions, conflict_pairs)
            results[user] = {
                "violations": conflicts,
                "suggested_removals": removals,
            }

    return results
