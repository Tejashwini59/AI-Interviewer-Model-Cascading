class InterviewManager:
    def __init__(self):
        self.domain = None
        self.questions = []
        self.current_question = 0
        self.answers = []
        self.score = 0
        self.is_started = False

    def start_interview(self, domain, questions):
        self.domain = domain
        self.questions = questions
        self.current_question = 0
        self.answers = []
        self.score = 0
        self.is_started = True

    def get_current_question(self):
        if self.current_question < len(self.questions):
            return self.questions[self.current_question]
        return None

    def save_answer(self, answer):
        self.answers.append(answer)
        self.current_question += 1

    def interview_completed(self):
        return self.current_question >= len(self.questions)