from django.shortcuts import render
def ML(request):
    course='machine learning'
    Tclass=21
    seat=20
    cduration='2.5 months'
    details={
        'c':course,
        'tc':Tclass,
        'cd':cduration,
        's':seat
    }
    
    return render(request,'ml/home.html',context=details)

