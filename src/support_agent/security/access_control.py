ROLES = {"admin", "agent", "customer"}


def check_access(user_role):
    return user_role in ROLES
