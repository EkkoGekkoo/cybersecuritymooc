from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.http import HttpResponse
from django.utils import timezone

from .models import Task

@login_required
def mainView(req):
    search = req.GET.get("search", "")

    # raw SQL instead of ORM statements for the sake of demonstration
    query = (
        f"SELECT * FROM pages_task "
        f"WHERE user_id = {req.user.id} " 
        f"AND content LIKE '%{search}%'"
    )
    tasks = Task.objects.raw(query)

    # tasks = Task.objects.raw(
    #     "SELECT * FROM pages_task "
    #     "WHERE user_id = %s AND content LIKE %s",
    #     [req.user.id, "%" + search + "%"]
    # )

    return render(req, "pages/index.html", {
        "tasks": tasks, 
        "search": search 
    })

@login_required
def taskView(req, task_id):
    task = Task.objects.filter(
        id=task_id
        # ,user=req.user
    ).first()

    if(not task):
        return render(req, "pages/notfound.html")


    return render(req, "pages/task.html", {"task": task})

def loginView(req): # unlimited 
    if req.method == "POST":
        username = req.POST.get("username") 
        password = req.POST.get("password")

        # key = f"login_attempts:{username}"
        # attempts = cache.get(key, 0)
        # if attempts >= 5:
        #     return HttpResponse(
        #         "Too many login attempts. Try again later.",
        #         status=429
        #     )
        
        user = authenticate(
            req,
            username=username,
            password=password
        )
    
        if user is not None:
            # cache.delete(key)
            login(req, user)
            return redirect("/")
        
        # cache.set(key, attempts + 1, timeout=60)

        # with open("security.txt", "a", encoding="utf-8") as file:
        #     file.write(
        #         f"{timezone.now()} - Failed login - "
        #         f"Username: {username!r} - "
        #         f"IP: {req.META.get('REMOTE_ADDR')}\n"
        #     )
 
        return render(req, "pages/login.html", {
            "error": "Invalid username or password"
        })
    
    return render(req, "pages/login.html")

def logoutView(req):
    if(req.method == "POST"):
        logout(req)
        return redirect("/login")
    return redirect("/")