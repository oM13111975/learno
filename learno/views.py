from enum import auto
from optparse import Option

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render

from .models import sign_up1


def mainmenu(req):
     return render(req,'learno/mainmenu.html')


#     return render(req,'learno/mainsignup.html')

from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import redirect, render



def mainsignup(request):
    error = ''  

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email_id')
        password = request.POST.get('password')

        if not username or not email or not password:
            error = 'yes'
            messages.error(request, "All fields are required.")
        elif sign_up1.objects.filter(username=username).exists():
            error = 'yes'
            messages.error(request, "Username already taken")
        else:
            try:
                sign_up1.objects.create_user(username=username, email_id=email, password=password)
                error = 'no'
                messages.success(request, "Account created successfully!")
            except Exception as e:
                error = 'yes'
                messages.error(request, f"Error creating account: {str(e)}")

    return render(request, 'learno/mainsignup.html', {'error': error})



from django.contrib import messages
#     return render(req, 'learno/mainlogin.html', locals())
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User, auth


def mainlogin(req):
    error = ""
    if req.method == 'POST':
        u = req.POST['user_log']  # This is the username
        p = req.POST['password_log']  # Password entered by the user
        
        # Authenticate using Django's built-in method
        user = auth.authenticate(req, username=u, password=p)  # This automatically checks the password hash
        
        if user is not None:
            print(f"User authenticated: {user.username}")
            auth.login(req, user)
            # error = "no"
            return redirect('home')
        else:
            # error = "yes"
            messages.info(req, "Invalid username or password.")
            return redirect('mainlogin')

    
    return render(req, 'learno/mainlogin.html', locals())
from django.shortcuts import redirect
from django.contrib.auth import logout
from django.contrib import messages

def user_logout(request):
    logout(request)
    return redirect('mainlogin')  # Redirect to the login page after logout



from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Quiz , Flashcard # Ensure Quiz model is imported

def home(request):
    user = request.user
    quizzes = Quiz.objects.all()  # Get all quizzes initially
    flashcards = Flashcard.objects.all()

    # Handle Profile Update
    if request.method == "POST":
        username = request.POST.get("username")
        email_id = request.POST.get("email_id")

        if username and email_id:  # Ensure fields are not empty
            user.username = username
            user.email = email_id  # Changed to 'email' if it's the User model
            user.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("home")
        else:
            messages.error(request, "Both fields are required.")

    # Handle Search Query
    search_query = request.GET.get('q', '').strip()  
    if search_query:
        quizzes = quizzes.filter(title__icontains=search_query)
        flashcards = flashcards.filter(title__icontains=search_query) 

    return render(request, 'learno/home.html', {'quizzes': quizzes, 'user': user,'flashcards': flashcards})


from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import AnswerForm, QuestionForm, QuizForm
from .models import Answer, Choice, Question, Quiz



from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Quiz, Question, Choice


def create_quiz(request):
    creator_id = request.user.id
    if request.method == 'POST':
        print(request.POST)

        # Create a new quiz
        title = request.POST.get('title')
        quiz = Quiz.objects.create(title=title, creator=request.user)
        print(f"Quiz Created: {quiz}")

        question_count = int(request.POST.get('question_count', 0)) 
        print(f"Total Questions: {question_count}")
        for q_index in range(question_count):
            question_text = request.POST.get(f'question_text_{q_index}')
            correct_answer = int(request.POST.get(f'correct_answer_{q_index}', -1))

            # Create question
            question = Question.objects.create(quiz=quiz, text=question_text)
            print(f"Question Created: {question}")

            # Loop through options (Assuming 4 options per question)
            for opt_index in range(4):
                option_text = request.POST.get(f'options_{q_index}_{opt_index}')
                is_correct = (opt_index == correct_answer)

                if option_text:  
                    Choice.objects.create(question=question, text=option_text, is_correct=is_correct)
                    print(f"Choice Created: {option_text}, Correct: {is_correct}")

        return redirect('create_quiz')  

    return render(request, 'learno/create_quiz.html')


from django.shortcuts import render, get_object_or_404
from .models import Quiz 






from django.shortcuts import render, get_object_or_404
from .models import Quiz, Question, Choice

def take_quiz(request, id):
    quiz = get_object_or_404(Quiz, id=id)  # Fetch the quiz by ID
    questions = quiz.questions.prefetch_related('choices')  # Get related questions and choices

    return render(request, 'learno/take_quiz.html', {'quiz': quiz, 'questions': questions})




import io
import base64
import matplotlib.pyplot as plt
from django.shortcuts import render, get_object_or_404
from .models import Quiz, Choice, Attempt, AttemptAnswer

def submit_quiz(request, id):
    quiz = get_object_or_404(Quiz, id=id)
    score = 0
    total = quiz.questions.count()

    if request.method == "POST":
        attempt = Attempt.objects.create(user=request.user, quiz=quiz, score=0)

        for question in quiz.questions.all():
            selected_choice_id = request.POST.get(f'question_{question.id}')
            selected_choice = None
            is_correct = False

            if selected_choice_id:
                selected_choice = Choice.objects.get(id=selected_choice_id)
                is_correct = selected_choice.is_correct
                if is_correct:
                    score += 1

            # Save attempt answer with the correct field name
            AttemptAnswer.objects.create(
                attempt=attempt,
                question=question,
                selected_choice=selected_choice,  
                is_correct=is_correct
            )

        # Update attempt score
        attempt.score = score
        attempt.save()

    # Generate Pie Chart
    labels = ['Correct', 'Incorrect']
    values = [score, total - score]
    colors = ['#2ecc71', '#e74c3c']  # Green for correct, Red for incorrect

    plt.figure(figsize=(5, 5))
    plt.pie(values, labels=labels, autopct='%1.1f%%', colors=colors, startangle=140)
    plt.title(f'Quiz Results: {quiz.title}')
    plt.legend(labels)
    plt.gca().set_facecolor('none')
    plt.gcf().patch.set_alpha(0)


    # Convert plot to PNG image in base64 format
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()

    # Encode image to display in HTML
    graphic = base64.b64encode(image_png).decode('utf-8')

    return render(request, 'learno/quiz_result.html', {'quiz': quiz, 'score': score, 'total': total, 'chart': graphic})


from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Quiz, Attempt,Flashcard


def your_activity(request):
    # Fetch quizzes created by the logged-in user
    created_quizzes = Quiz.objects.filter(creator=request.user)

    # Fetch attempts related to these quizzes
    attempts = Attempt.objects.filter(user=request.user).select_related( 'quiz')
    create_flashcard = Flashcard.objects.filter(creator=request.user)


    return render(request, 'learno/your_activity.html', {
        'created_quizzes': created_quizzes,
        'attempts':attempts ,
        'created_flashcards': create_flashcard  # Pass flashcards to template

    })

from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Quiz, Flashcard

def delete_quiz(request, quiz_id):
    if request.method == 'POST':
        quiz = get_object_or_404(Quiz, id=quiz_id, creator=request.user)  # Ensure only the creator can delete
        quiz.delete()
    return redirect('your_activity')  # Redirect back to the activity page

def delete_flashcard(request, flashcard_id):
    if request.method == 'POST':
        flashcard = get_object_or_404(Flashcard, id=flashcard_id, creator=request.user)  # Ensure only the creator can delete
        flashcard.delete()
    return redirect('your_activity')


import io
import base64
import numpy as np
import matplotlib.pyplot as plt
from django.shortcuts import render, get_object_or_404
from .models import Quiz, Attempt, AttemptAnswer



import io
import base64
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.animation as animation
from django.shortcuts import render, get_object_or_404
from .models import Quiz, Attempt, AttemptAnswer
import matplotlib.pyplot as plt
    
import tempfile
from django.shortcuts import render, get_object_or_404
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import seaborn as sns
import io
import base64
import tempfile
from .models import Quiz, Attempt, AttemptAnswer

def quiz_analyses(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    attempts = Attempt.objects.filter(quiz=quiz).order_by("-score")
    questions = quiz.questions.all()

    # Initialize counters for correct, wrong, and skipped answers
    correct_counts = {q.id: 0 for q in questions}
    wrong_counts = {q.id: 0 for q in questions}
    skipped_counts = {q.id: 0 for q in questions}

    for attempt in attempts:
        for answer in AttemptAnswer.objects.filter(attempt=attempt):
            if answer.is_correct:
                correct_counts[answer.question.id] += 1
            elif not answer.selected_choice:  # If not answered
                skipped_counts[answer.question.id] += 1
            else:
                wrong_counts[answer.question.id] += 1

    # Prepare Data for Visualization
    question_labels = [q.text[:30] + "..." for q in questions]  # Shortened text
    correct_values = [correct_counts[q.id] for q in questions]
    wrong_values = [wrong_counts[q.id] for q in questions]
    skipped_values = [skipped_counts[q.id] for q in questions]

    def plot_and_encode(x_labels, y_values, title, color):
        """Generates a base64 encoded image from a bar plot."""
        sns.set_style("whitegrid")
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.barh(x_labels[::-1], y_values[::-1], color=color)
        ax.set_xlabel("Number of Answers")
        ax.set_title(title)
        
        buffer = io.BytesIO()
        fig.savefig(buffer, format="png", bbox_inches="tight")
        buffer.seek(0)
        return base64.b64encode(buffer.getvalue()).decode()

    # Generate static graphs
    correct_image = plot_and_encode(question_labels, correct_values, "Correct Answers Per Question", "green")
    wrong_image = plot_and_encode(question_labels, wrong_values, "Incorrect Answers Per Question", "red")
    skipped_image = plot_and_encode(question_labels, skipped_values, "Skipped Questions", "gray")

    
    # Render the page with all graphs
    return render(request, 'learno/quiz_analyses.html', {
        'quiz': quiz,
        'attempts': attempts,
        'correct_image': correct_image,
        'wrong_image': wrong_image,
        'skipped_image': skipped_image,
    })


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Flashcard
from .forms import FlashcardForm  
# View all flashcards

def flashcard_list(request):
    flashcards = Flashcard.objects.filter(creator=request.user)  
    return render(request, 'flashcards/flashcard_list.html', {'flashcards': flashcards})

# View a single flashcard

def flashcard_detail(request, flashcard_id):
    flashcard = get_object_or_404(Flashcard, id=flashcard_id)
    return render(request, 'learno/flashcard_detail.html', {'flashcard': flashcard})

# Create a new flashcard

def create_flashcard(request):
    if request.method == "POST":
        form = FlashcardForm(request.POST)
        if form.is_valid():
            flashcard = form.save(commit=False)
            flashcard.creator = request.user 
            flashcard.save()
            form = FlashcardForm()
    else:
        form = FlashcardForm()
    
    return render(request, 'learno/flashcard_form.html', {'form': form})





        

    





