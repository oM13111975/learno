from django.test import TestCase

# Create your tests here.
# from django.shortcuts import render, get_object_or_404
# from .models import Quiz, Attempt

# def quiz_analyses(request, quiz_id):
#     quiz = get_object_or_404(Quiz, id=quiz_id)
#     attempts = Attempt.objects.filter(quiz=quiz).order_by('-score', 'attempted_at')  # Sorted by highest score

#     return render(request, 'learno/quiz_analyses.html', {'quiz': quiz, 'attempts': attempts})
# import matplotlib.pyplot as plt
# import numpy as np
# import io
# import urllib
# import base64
# from django.shortcuts import render, get_object_or_404
# from .models import Quiz, Attempt, Question, AttemptAnswer

# def quiz_analyses(request, quiz_id):
#     quiz = get_object_or_404(Quiz, id=quiz_id)
#     attempts = Attempt.objects.filter(quiz=quiz).order_by('-score', 'attempted_at')  # Sorted by highest score
#     questions = quiz.questions.all()

#     # Initialize question analysis counters
#     correct_counts = {q.id: 0 for q in questions}
#     wrong_counts = {q.id: 0 for q in questions}
#     skipped_counts = {q.id: 0 for q in questions}

#     # Analyze attempts
#     for attempt in attempts:
#         attempt_answers = AttemptAnswer.objects.filter(attempt=attempt)
#         for answer in attempt_answers:
#             if answer.is_correct:
#                 correct_counts[answer.question.id] += 1
#             elif not answer.selected_option:  # Not attempted
#                 skipped_counts[answer.question.id] += 1
#             else:
#                 wrong_counts[answer.question.id] += 1

#     # Prepare Data for Visualization
#     question_labels = [q.text[:30] + "..." for q in questions]  # Shorten question text
#     correct_values = [correct_counts[q.id] for q in questions]
#     wrong_values = [wrong_counts[q.id] for q in questions]
#     skipped_values = [skipped_counts[q.id] for q in questions]

#     # 📊 **Plot the Analysis**
#     fig, ax = plt.subplots(figsize=(10, 6))
#     bar_width = 0.3
#     index = np.arange(len(questions))

#     ax.bar(index, correct_values, bar_width, label="Correct", color="green")
#     ax.bar(index + bar_width, wrong_values, bar_width, label="Wrong", color="red")
#     ax.bar(index + 2 * bar_width, skipped_values, bar_width, label="Skipped", color="gray")

#     ax.set_xlabel("Questions")
#     ax.set_ylabel("Number of Responses")
#     ax.set_title(f"Quiz Analysis: {quiz.title}")
#     ax.set_xticks(index + bar_width)
#     ax.set_xticklabels(question_labels, rotation=45, ha="right")
#     ax.legend()

#     # Convert to Image for Django Template
#     buf = io.BytesIO()
#     plt.savefig(buf, format="png")
#     buf.seek(0)
#     image_base64 = base64.b64encode(buf.getvalue()).decode("utf-8")
#     buf.close()

#     return render(request, "learno/quiz_analyses.html", {
#         "quiz": quiz,
#         "attempts": attempts,
#         "image_base64": image_base64,
#     })