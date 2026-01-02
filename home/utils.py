def is_writer(user):
    return hasattr(user, 'profile') and user.profile.role == 'writer'
