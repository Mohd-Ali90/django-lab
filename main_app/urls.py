from django.urls import path
from . import views


urlpatterns = [
   path('',views.homepage),
   path('cars/',views.car_list),
   path('cars/<int:id>',views.car_details),
   path('cars/create', views.car_create),
   path('cars/<int:id>/edit/',views.update_car),
   path('cars/<int:id>/delete/', views.delete_car),
   path('sellers/create',views.SellerCreateView.as_view()),
   path('sellers/',views.SellerListView.as_view()),
   path('sellers/<int:id>/',views.SellerDetailView.as_view()),
   path('sellers/<int:id>/edit/',views.SellerUpdateView.as_view()),
   path('sellers/<int:id>/delete/',views.SellerDeleteView.as_view()),
   path('auth/signup/', views.SignUpView.as_view())
]
