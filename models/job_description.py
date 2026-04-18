class JobDescription:
    def __init__(self, description_text):
        self.job_id = None
        self.description_text = description_text
        self.required_skills = []

    def extract_keywords(self):
        # Simple NLP keyword extraction from self.description_text
        ...