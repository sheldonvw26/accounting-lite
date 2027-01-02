from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, id, full_name, email, password_hash, role, active):
        self.id = id
        self.full_name = full_name
        self.email = email
        self.password_hash = password_hash
        self.role = role
        self.active = active

    @property
    def is_active(self):
        return bool(self.active)