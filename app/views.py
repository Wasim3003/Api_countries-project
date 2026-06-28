from django.shortcuts import render
import requests
# Create your views here.
def index(request):
    context={}
    if request.method=='POST':
        country=request.POST.get('country')
        data=requests.get(f"https://restcountries.com/v3.1/name/{country}").json()

        context={
            'data':data
        }

    return render(request,'index.html',context)