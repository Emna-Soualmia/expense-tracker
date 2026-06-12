from django.urls import path
from . import views

urlpatterns =[
    path('', views.home, name='home'),
    path('add/', views.add_expense, name='add'),
    path("expenses/", views.view_expenses, name="expenses"),
    path("delete/<int:expense_id>/", views.delete_expense, name="delete"),
    path("edit/<int:expense_id>/", views.edit_expense, name="edit"),
    path("summary/", views.summary, name="summary"),
    path("monthly/", views.monthly_summary, name="monthly"),
    ]