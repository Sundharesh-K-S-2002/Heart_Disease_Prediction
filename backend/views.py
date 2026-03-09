from django.shortcuts import render,redirect
from django.contrib import messages
from .models import *
import json
import numpy as np
import joblib
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import os
from django.contrib.auth.decorators import login_required




# Create your views here.

def index(request):
    return render(request,"index.html")

# def login_page(request):
    
#     if request.method == "POST":
#         email = request.POST.get("email")
#         password = request.POST.get("password")

#         try:
#             user = User.objects.get(email=email, password=password)

#             # session store user id
#             request.session["user_id"] = user.id

#             messages.success(request, "Login Successfully")

#             return redirect("dashboard")

#         except User.DoesNotExist:
#             messages.error(request, "Invalid Username or Password")

#     return render(request,"login.html")

def login_page(request):
    
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email, password=password)

            request.session["user_id"] = user.id

            messages.success(request, "Login Successfully")

            return redirect("login")   # login page ku thirumba varum

        except User.DoesNotExist:

            messages.error(request, "Invalid Username or Password")

            return redirect("login")

    return render(request,"login.html")


def signup_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirmPassword = request.POST.get('confirmPassword')

        # Check password match
        if password != confirmPassword:
            messages.error(request, "Passwords do not match!")
            return redirect('signup')

        # Check existing user
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('signup')

        try:
            User.objects.create(
                username=username,
                email=email,
                password=password
            )
            messages.success(request, "User Created Successfully ✅")
            return redirect('login')

        except:
            messages.error(request, "User Not Created ❌")
            return redirect('signup')

    return render(request, "signup.html")

# def signup_page(request):
#     if request.method == "POST":

#         username = request.POST.get("username")
#         email = request.POST.get("email")
#         password = request.POST.get("password")
#         confirmPassword = request.POST.get("confirmPassword")

#         print("USERNAME:", username)   # DEBUG
#         print("EMAIL:", email)

#         if not username or not email or not password or not confirmPassword:
#             messages.error(request, "All fields required")
#             return redirect("signup")

#         if password != confirmPassword:
#             messages.error(request, "Passwords do not match")
#             return redirect("signup")

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists")
#             return redirect("signup")
#         else:
#             User.objects.create_user(
#             username=username,
#             email=email,
#             password=password
#             )

#         messages.success(request, "User Created Successfully ✅")
#         return redirect("login")

#     return render(request, "signup.html")


# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# model_path = os.path.join(BASE_DIR, "Logistic_Regresssion_heart_disease_model.pkl")

# model = joblib.load(model_path)


# @csrf_exempt
# def predict_heart(request):
#     if request.method == "POST":
#         try:
#             data = json.loads(request.body)

#             # Get input parameters
#             age = data.get("age")
#             sex = data.get("sex")
#             cp = data.get("cp")
#             trestbps = data.get("trestbps")
#             chol = data.get("chol")
#             fbs = data.get("fbs")
#             restecg = data.get("restecg")
#             thalach = data.get("thalach")
#             exang = data.get("exang")
#             oldpeak = data.get("oldpeak")
#             slope = data.get("slope")
#             ca = data.get("ca")
#             thal = data.get("thal")

#             # Convert into numpy array
#             input_data = np.array([[age, sex, cp, trestbps, chol,
#                                     fbs, restecg, thalach,
#                                     exang, oldpeak, slope,
#                                     ca, thal]])

#             prediction = model.predict(input_data)

#             result = "Heart Disease Detected" if prediction[0] == 1 else "No Heart Disease"

#             return JsonResponse({
#                 "prediction": int(prediction[0]),
#                 "result": result
#             })

#         except Exception as e:
#             return JsonResponse({"error": str(e)})

#     return JsonResponse({"message": "Send POST request"})


# new code of pridication


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "Logistic_Regresssion_heart_disease_model.pkl")

model = joblib.load(model_path)


# def heart_page(request):

#     result = None

#     if request.method == "POST":

#         user_id = request.POST.get("user_id")
        
#         name = request.POST.get("name")
#         age = request.POST.get("age")
#         sex = request.POST.get("sex")
#         cp = request.POST.get("cp")
#         trestbps = request.POST.get("trestbps")
#         chol = request.POST.get("chol")
#         fbs = request.POST.get("fbs")
#         restecg = request.POST.get("restecg")
#         thalach = request.POST.get("thalach")
#         exang = request.POST.get("exang")
#         oldpeak = request.POST.get("oldpeak")
#         slope = request.POST.get("slope")
#         ca = request.POST.get("ca")
#         thal = request.POST.get("thal")

#         input_data = np.array([[age, sex, cp, trestbps, chol,
#                                 fbs, restecg, thalach,
#                                 exang, oldpeak, slope,
#                                 ca, thal]])

#         prediction = model.predict(input_data)

#         result = "Heart Disease Detected" if prediction[0] == 1 else "No Heart Disease"

#         user = User.objects.get(id=user_id)

#         # store data in database
#         HeartProblem.objects.create(
#             user=user,
#             name=name,
#             age=age,
#             sex=sex,
#             cp=cp,
#             trestbps=trestbps,
#             chol=chol,
#             fbs=fbs,
#             restecg=restecg,
#             thalach=thalach,
#             exang=exang,
#             oldpeak=oldpeak,
#             slope=slope,
#             ca=ca,
#             thal=thal,
#             prediction=int(prediction[0]),
#             result=result
#         )

#     return render(request, "heart.html", {"result": result})



def heart_page(request):

    result = None

    if request.method == "POST":

        user = request.session.get("user_id")   # logged in user

        name = request.POST.get("name")

        age = int(request.POST.get("age"))
        sex = int(request.POST.get("sex"))
        cp = int(request.POST.get("cp"))
        trestbps = int(request.POST.get("trestbps"))
        chol = int(request.POST.get("chol"))
        fbs = int(request.POST.get("fbs"))
        restecg = int(request.POST.get("restecg"))
        thalach = int(request.POST.get("thalach"))
        exang = int(request.POST.get("exang"))
        oldpeak = float(request.POST.get("oldpeak"))
        slope = int(request.POST.get("slope"))
        ca = int(request.POST.get("ca"))
        thal = int(request.POST.get("thal"))

        input_data = np.array([[age, sex, cp, trestbps, chol,
                                fbs, restecg, thalach,
                                exang, oldpeak, slope,
                                ca, thal]])

        print("input_data:", input_data)

        prediction = model.predict(input_data)

        result = "Heart Disease Detected" if prediction[0] == 1 else "No Heart Disease"

        HeartProblem.objects.create(
            user_id_id=user,
            name=name,
            age=age,
            sex=sex,
            cp=cp,
            trestbps=trestbps,
            chol=chol,
            fbs=fbs,
            restecg=restecg,
            thalach=thalach,
            exang=exang,
            oldpeak=oldpeak,
            slope=slope,
            ca=ca,
            thal=thal,
            prediction=int(prediction[0]),
            result=result
        )

    return render(request, "heart.html", {"result": result})

def dashboard(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    user = User.objects.get(id=user_id)

    predictions = HeartProblem.objects.filter(user_id=user)

    context = {
        "user": user,
        "predictions": predictions
    }

    return render(request, "dashboard.html", context)