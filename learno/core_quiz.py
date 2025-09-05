# from typing import List, Dict

# class Quiz:
#     def __init__(self, title: str, creator: str):
#         self.title = title
#         self.creator = creator
#         self.questions: List['Question'] = []

#     def add_question(self, question: 'Question'):
#         self.questions.append(question)

# class Question:
#     def __init__(self, text: str):
#         self.text = text
#         self.answers: List['Answer'] = []

#     def add_answer(self, answer: 'Answer'):
#         self.answers.append(answer)

# class Answer:
#     def __init__(self, text: str, is_correct: bool):
#         self.text = text
#         self.is_correct = is_correct

# def create_quiz(request) -> Quiz:
#     """
#     This function will create a Quiz object from the request data.
#     """
#     # if request.method == "GET":
#     #     data = request.GET  # Get data from the URL query parameters
#     if request.method == "POST":
#         data = request.POST  # Get data from the form submission
#     else:
#         data = {}

#     # Fetch quiz title and creator (default if not present)
#     title = data.get("title", "Untitled Quiz")
#     creator = data.get("creator", "Anonymous")
#     quiz = Quiz(title=title, creator=creator)

#     # Get questions and correct answers from POST or GET data
#     questions = data.getlist("questions")  # Use getlist for multiple questions
#     correct_answers = data.getlist("correct_answers")

#     for i, question_text in enumerate(questions):
#         if question_text.strip():  # Only create question if text is non-empty
#             question = Question(text=question_text)
#             options = data.getlist(f"options_{i}")  # Get options for each question

#             for j, option_text in enumerate(options):
#                 is_correct = (str(j) == correct_answers[i])  # Mark correct answer
#                 answer = Answer(text=option_text, is_correct=is_correct)
#                 question.add_answer(answer)

#             quiz.add_question(question)

#     return quiz


# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from typing import List

# class Quiz:
#     def __init__(self, title: str, creator: str):
#         self.title = title
#         self.creator = creator
#         self.questions: List['Question'] = []

#     def add_question(self, question: 'Question'):
#         self.questions.append(question)

#     def to_dict(self):
#         """Convert Quiz object to dictionary format for JSON response"""
#         return {
#             "title": self.title,
#             "creator": self.creator,
#             "questions": [q.to_dict() for q in self.questions],
#         }

# class Question:
#     def __init__(self, text: str):
#         self.text = text
#         self.answers: List['Answer'] = []

#     def add_answer(self, answer: 'Answer'):
#         self.answers.append(answer)

#     def to_dict(self):
#         return {
#             "text": self.text,
#             "answers": [a.to_dict() for a in self.answers],
#         }

# class Answer:
#     def __init__(self, text: str, is_correct: bool):
#         self.text = text
#         self.is_correct = is_correct

#     def to_dict(self):
#         return {"text": self.text, "is_correct": self.is_correct}

# @csrf_exempt  # Disable CSRF for simplicity (use better security in production)
# def create_quiz(request):
#     """
#     Django view to create a quiz object from request data.
#     """
#     if request.method == "POST":
#         data = request.POST  # Get form data

#         # Fetch quiz title and creator
#         title = data.get("title", "Untitled Quiz")
#         creator = data.get("creator", "Anonymous")
#         quiz = Quiz(title=title, creator=creator)

#         # Get questions and correct answers
#         questions = data.getlist("questions")  # List of question texts
#         correct_answers = data.getlist("correct_answers")  # List of correct answer indices

#         for i, question_text in enumerate(questions):
#             if question_text.strip():  # Ignore empty questions
#                 question = Question(text=question_text)

#                 options = data.getlist(f"options_{i}")  # Get options for each question

#                 for j, option_text in enumerate(options):
#                     is_correct = (str(j) == correct_answers[i])  # Check correct answer
#                     answer = Answer(text=option_text, is_correct=is_correct)
#                     question.add_answer(answer)

#                 quiz.add_question(question)

#         return JsonResponse({"message": "Quiz created successfully!", "quiz": quiz.to_dict()})

#     return JsonResponse({"error": "Invalid request method"}, status=400)

