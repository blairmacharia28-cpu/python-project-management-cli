
class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    def to_dict(self):
        """Convert user information into a dictionary."""
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data):
        """Create a User object from a dictionary."""
        return cls(
            data["user_id"],
            data["name"],
            data["email"]
        )

    def __str__(self):
        return f"User ID: {self.user_id}, Name: {self.name}, Email: {self.email}"
