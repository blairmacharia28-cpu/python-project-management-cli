
import unittest
from user import User


class TestUser(unittest.TestCase):

    def setUp(self):
        """Create a sample user before each test."""
        self.user = User(
            user_id=1,
            name="John Doe",
            email="john@example.com"
        )

    def test_user_creation(self):
        """Test that a user is created successfully."""
        self.assertEqual(self.user.user_id, 1)
        self.assertEqual(self.user.name, "John Doe")
        self.assertEqual(self.user.email, "john@example.com")

    def test_user_has_empty_projects(self):
        """Test that a new user has no projects."""
        self.assertEqual(self.user.get_projects(), [])

    def test_add_project(self):
        """Test adding a project to a user."""
        project = "Website Development"

        self.user.add_project(project)

        self.assertIn(project, self.user.get_projects())

    def test_add_multiple_projects(self):
        """Test adding multiple projects to a user."""
        project1 = "Website Development"
        project2 = "Mobile App"

        self.user.add_project(project1)
        self.user.add_project(project2)

        self.assertEqual(len(self.user.get_projects()), 2)
        self.assertIn(project1, self.user.get_projects())
        self.assertIn(project2, self.user.get_projects())

    def test_user_to_dict(self):
        """Test converting user information into a dictionary."""
        user_data = self.user.to_dict()

        self.assertEqual(user_data["user_id"], 1)
        self.assertEqual(user_data["name"], "John Doe")
        self.assertEqual(user_data["email"], "john@example.com")
        self.assertEqual(user_data["projects"], [])

    def test_to_dict_with_projects(self):
        """Test dictionary conversion when projects exist."""
        self.user.add_project("Portfolio Website")

        user_data = self.user.to_dict()

        self.assertIn("Portfolio Website", user_data["projects"])


if __name__ == "__main__":
    unittest.main()
