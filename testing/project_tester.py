from project.project_validator import ProjectValidator

class ProjectTester:
    def __init__(self):
        self.validator = ProjectValidator()

    def run(self, path):
        return self.validator.validate(path)
