class ScoreCalculator:
    def __init__(self):
        self.keyword_weight = 0.40   # per SRS FR8
        self.semantic_weight = 0.30
        self.format_weight = 0.30

    def calculate_final_score(self, keyword_score, semantic_score, format_score):
        return round(
            (keyword_score * self.keyword_weight) +
            (semantic_score * self.semantic_weight) +
            (format_score * self.format_weight),
            1
        )