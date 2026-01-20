from django.contrib import admin
from django.urls import path
from .import views
 
urlpatterns = [
    #path('admin/', admin.site.urls),
    path('register/', views.register_page,name='register_page'),
    path('',views.login_page, name='login_page'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_function, name='logout_function'),

    #--------------Cash Part-------------------------

    path('cash_list/', views.cash_list, name='cash_list'),
    path('cash_add/', views.cash_add, name='cash_add'),
    path('edit_cash/<int:pk>/', views.cash_edit, name='cash_edit'),
    path('delete_cash/<int:pk>/', views.delete_cash, name='delete_cash'),

    #-----------------Expense----------------------
    path('expense_list/', views.expense_list, name='expense_list'),
    path('add_expense/', views.expense_add, name='expense_add'),
    path('edit_expense/<int:pk>/', views.edit_expense, name='edit_expense'),
    path('delete_expense/<int:pk>/', views.delete_expense, name='delete_expense'),
    path('transaction/', views.transaction, name='transaction'),
] 