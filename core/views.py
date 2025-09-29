from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import LoginForm
from .models import Project, Task, Note
from .forms import ProjectForm, TaskForm, NoteForm
from .models import Product
from django.utils import timezone
from django.db.models import Count
import datetime


@login_required
def dashboard(request):
    projects = Project.objects.filter(owner=request.user)
    tasks_due = Task.objects.filter(project__owner=request.user, due_date__isnull=False).order_by('due_date')[:10]
    notes = Note.objects.filter(owner=request.user).order_by('-created')[:8]
    # Đếm tổng số sản phẩm
    total_products = Product.objects.count()
    # Đếm số sản phẩm mới trong tháng hiện tại
    now = timezone.now()
    products_this_month = Product.objects.filter(
        created_at__year=now.year,
        created_at__month=now.month
    ).count()
    context = {
        "projects": projects,
        "tasks_due": tasks_due,
        "notes": notes,
        "total_products": total_products,
        "products_this_month": products_this_month,
    }
    return render(request, "core/dashboard.html", context)

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)
    tasks = project.tasks.all()

    if request.method == 'POST' and 'new_task' in request.POST:
        form = TaskForm(request.POST)
        if form.is_valid():
            t = form.save(commit=False)
            t.project = project
            t.save()
            form.save_m2m()
            return redirect('core:project_detail', pk=project.pk)
    else:
        form = TaskForm()

    return render(
        request,
        'core/project_detail.html',
        {'project': project, 'tasks': tasks, 'form': form}
    )

def user_login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                next_url = request.GET.get("next", "core:dashboard")  # về dashboard nếu không có next
                return redirect(next_url)
            else:
                messages.error(request, "Tên đăng nhập hoặc mật khẩu không đúng.")
    else:
        form = LoginForm()

    return render(request, "core/login.html", {"form": form})


def user_logout(request):
    logout(request)
    return redirect("core:login")

@login_required
def product_detail(request, code):
    product = get_object_or_404(Product, code=code)
    return render(request, "core/product_detail.html", {"product": product})

@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, "core/product_list.html", {"products": products})
