from django.shortcuts import render,redirect
from dual_app.models import*
from dual_app.forms import*


def home_page(request):
    return render(request,'home.html')


def product_list(request):
    product_data = ProductModel.objects.all()

    context={
        "product_data" : product_data
    }

    return render(request, 'product.html', context)
def add_product(request):
    if request.method=='POST':
        form_data = ProductForm(request.POST,request.FILES)
        if form_data.is_valid():
            form_data.save()
            return redirect('product_list')
    form_data = ProductForm()
    context={
        'form_data' : form_data
    }
    return render(request, 'addproduct.html',context)


def student_info(request):
    student_data = StudentModel.objects.all()
    context = {
        'student_data':student_data
    }

    return render(request,'student.html',context)


def add_student(request):
    if request.method == "POST":
      name_data = request.POST.get('name')
      email = request.POST.get('email')
      address = request.POST.get('address')
      admission_date = request.POST.get('admission_date')


      StudentModel.objects.create(

        name = name_data,
        email = email,
        address = address,
        admission_date = admission_date
        )
      return redirect('student_info')
    return render(request,'addstudent.html')


def student_detail(request,t_id):
   student_data = StudentModel.objects.get(id=t_id)
   
   context = {
      "student_data" : student_data
   }
   return render(request,'studentdetail.html',context)

def student_delete(request,id):
   StudentModel.objects.get(id = id).delete()
   return redirect('student_info')

def student_edit(request,id):
   
   student_data = StudentModel.objects.get(id = id)
   if request.method == "POST":
      name= request.POST.get('name')
      email = request.POST.get('email')
      address = request.POST.get('address')
      admission_date = request.POST.get('admission_date')
      student_data.name = name
      student_data.email = email
      student_data.address = address
      student_data.admission_date= admission_date
      student_data.save()
   
   
      return redirect('student_info')
      
   context = {
        'student_data':student_data
    }

   return render(request,'studentedit.html',context)