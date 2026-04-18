class SkillGapAnalyzer:
    def identify_skill_gap(self, job_skills, resume_skills):
        resume_lower = [s.lower() for s in resume_skills]
        missing = [s for s in job_skills if s.lower() not in resume_lower]
        matched = [s for s in job_skills if s.lower() in resume_lower]
        return {
            'missing_skills': missing,
            'matched_skills': matched,
            'coverage_percent': round(len(matched) / len(job_skills) * 100, 1) if job_skills else 0
        }