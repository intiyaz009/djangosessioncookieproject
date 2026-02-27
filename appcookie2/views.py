from django.template.context_processors import request
from django.views import View

from django.shortcuts import render
from django.views.generic import ListView


# Create your views here.
class homeview(View):
    def get(self,request):
        return render(request,'base.html')

class addview(View):
    def get(self,request):
        return render(request,'addresults.html',context={'msg':''})
    def post(self,request):
        sname=request.POST.get('sname')
        maths = request.POST.get('maths')
        science = request.POST.get('science')
        social = request.POST.get('social')
        english = request.POST.get('english')
        request.session[sname]=(maths,science,social,english,int(maths)+int(social)+int(science)+int(english))
        return render(request,'addresults.html',context={'msg':'Results Added'})

class viewresults(View):
    def get(self,request):
        items = request.session.items()
        print(items)
        return render(request,'viewresults.html',context={'student':items})

class updateview(View):
    def get(self,request):
        return render(request,'update.html',context={'msg':'Results Updated'})

    def post(self,request):
        sname = request.POST.get('sname')
        if sname in request.session:
            maths = request.POST.get('maths')
            science = request.POST.get('science')
            social = request.POST.get('social')
            english = request.POST.get('english')
            request.session[sname]=(maths,science,social,english,int(maths)+int(science)+int(social)+int(english))
            return render(request,'update.html',context={'msg':'Updated Successfully'})
        else:
            return render(request, 'update.html', context={'msg': 'Name not found'})


class deleteview(View):
    def get(self,request):
        return render(request,'delete.html',context={'msg':''})

    def post(self,request):
        sname = request.POST.get('sname')
        if sname  in request.session:
            del request.session[sname]
            return render(request,'delete.html',context={'msg':'Student Deleted'})
        else:
            return render(request, 'delete.html', context={'msg': 'Invalid Student Name'})
