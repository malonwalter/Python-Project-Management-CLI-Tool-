from models.person import Person


class User(Person):
    """Represents a system user."""

    id_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)

        self.id = User.id_counter
        User.id_counter += 1

        self.projects = []

    @property
    def user_name(self):
        return self.name

    @user_name.setter
    def user_name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        self.name = value

    def add_project(self, project):
        self.projects.append(project)

    def __str__(self):
        return f"User(ID={self.id}, Name={self.name})"