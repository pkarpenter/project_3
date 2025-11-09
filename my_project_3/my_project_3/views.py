from django.http import HttpResponse
from django.shortcuts import render

def index(request):
 return render(request, 'index.html')


def Return(request):
 return render(request, 'Return.html')



def saveenquiry(request):
 return render(request ,'Return.html')




