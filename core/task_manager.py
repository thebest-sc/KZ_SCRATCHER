from project.project_builder import ProjectBuilder
from project.project_validator import ProjectValidator

class TaskManager:
    def __init__(self):
        self.builder = ProjectBuilder()
        self.validator = ProjectValidator()

    def create_game(self, spec, output_path):
        self.builder.build(spec, output_path)
        return self.validator.validate(output_path)
