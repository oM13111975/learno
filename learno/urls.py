from django.contrib import admin
from django.urls import path

from learno import views

urlpatterns = [
    # path('',views.index,name='index'),
    path('',views.mainmenu,name="mainmenu"),
      path('signup/',views.mainsignup,name="mainsignup"),
        path('login/',views.mainlogin,name="mainlogin"),
        path('home/',views.home,name='home'),
        # path('quiz/<int:id>/', views.quiz_detail, name='quiz_detail'),
        path('create_quiz/',views.create_quiz,name='create_quiz'),
        path('quiz/<int:id>/', views.take_quiz, name='take_quiz'),
        path('quiz/<int:id>/submit/', views.submit_quiz, name='submit_quiz'),
          path('your_activity/',views.your_activity,name='your_activity'),
        path('learno/<int:quiz_id>/analyses/', views.quiz_analyses, name='quiz_analyses'),
         path('logout/', views.user_logout, name='logout'),
            #  path("quiz_result/<int:attempt_id>/", views.quiz_result, name="quiz_result"),
          # path('flashcards/', flashcard_list, name='flashcard_list'),
    path('flashcards/create/', views.create_flashcard, name='create_flashcard'), 
        path('flashcards/<int:flashcard_id>/', views.flashcard_detail, name='flashcard_detail'),
         path('delete-quiz/<int:quiz_id>/', views.delete_quiz, name='delete_quiz'),
    path('delete-flashcard/<int:flashcard_id>/', views.delete_flashcard, name='delete_flashcard'),

 


      


    
]