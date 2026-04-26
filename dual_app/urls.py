from django.urls import path
from dual_app.views import*

urlpatterns = [
    path('',home_page,name='home_page'),
    path('product/',product_list,name='product_list'),
    path('add-product/',add_product,name='add_product'),
    path('students/',student_info,name='student_info'),
    path('addstudent', add_student,name='addstudent'),
    path('studentdetail/<int:t_id>/', student_detail,name='student_detail'),
    path('studentdelete/<str:id>/',student_delete,name='student_delete'),
    path('studentedit/<int:id>/',student_edit,name='student_edit'),
]
