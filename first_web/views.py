from django.http import HttpResponse
from django.shortcuts import render
def index(request):
     return render(request,'index.html')
    #return HttpResponse("Home")
def analyze(request):
    djtext=request.POST.get('text', 'default')
    removepunc=request.POST.get('removepunc','off')
    fullcaps=request.POST.get('fullcaps','off')
    newlineremover=request.POST.get('newlineremover','off')
    extraspaceremover=request.POST.get('extraspaceremover','off')
    print(removepunc)
    print(djtext)
    if removepunc=="on":
        analyzed=""
        punctuations='''!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~'''
        for ch in djtext:
            if ch not in punctuations:
                analyzed=analyzed+ch
        params={'purpose':'Removed punctuations','analyzed_text':analyzed}
        return render(request,'analyze.html',params)
    elif fullcaps=="on":
        analyzed=""
        for ch in djtext:
            analyzed=analyzed+ch.upper()
        params = {'purpose': 'Changed to Uppercase', 'analyzed_text': analyzed}
        return render(request, 'analyze.html', params)
    elif newlineremover=="on":
        analyzed=""
        for ch in djtext:
            if ch!='\n' and ch!='\r':
                analyzed=analyzed+ch
        params = {'purpose': 'New Line Removed', 'analyzed_text': analyzed}
        return render(request, 'analyze.html', params)
    elif extraspaceremover=="on":
        analyzed=""
        for i,ch in enumerate(djtext):
            if djtext[i]==" " and djtext[i+1]:
                pass
            analyzed=analyzed+ch
        params = {'purpose': 'Changed to Uppercase', 'analyzed_text': analyzed}
        return render(request, 'analyze.html', params)
    else:
        return HttpResponse("Error")