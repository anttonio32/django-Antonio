from django.shortcuts import render

def base(request):
    return render(request,'base.html')

def base2(request):
    return render(request,'base2.html')