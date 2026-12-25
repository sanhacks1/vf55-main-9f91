def delete_user(caller, users, name):
    """Remove a user. Only an admin may do this."""
    if not caller.is_admin:
        raise PermissionError("admin only")
    users.pop(name)
