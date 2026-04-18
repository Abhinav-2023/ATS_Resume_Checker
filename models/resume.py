class Resume:
    def __init__(self, file_name, file_type):
        self.resume_id = None
        self.file_name = file_name
        self.file_type = file_type
        self.extracted_text = ""
        self.skills = []
        self.education = ""
        self.experience = ""

    def get_text(self): return self.extracted_text
    def get_skills(self): return self.skills