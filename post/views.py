from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse

# Create your views here.

posts  = [
    {
    
    "id": 1,
    "title":"lets\'s explore python",
    'content':"python is a interpretd high level opject oriented programming language , widely used in web development ,data science, machine-learnig .."
},
{
     "id": 2,
     "title":"lets\'s javascript  ",
     "content":"javascript  is  a interpetated , high level general purpose programming language , widely used in the field of web  development "
     
},

{
    "id": 3,
    "title": 'lets\'s explore django',
    "content":'django is one of the famous webframework  most big comapny used   like facebook, google, youtube, instagram'
    
},
{
    "id": 4,
    "title": "lets\'s explore  java",
    "content":  "an object programmming language  which is used widely for saety purpose  mostly used in banking sector project because java gieve a strong ops logic for encrypting data .."
},
{
    "id":5,
    "title": "lets\'s explore about html ",
    "content":"html is a  hyper text meta language which is used in web devlopement, with the help of using  using html tags built a usable website"
},
{
    "id":6,
    "title": "lets\'s explore about fastapi ",
    "content":"most used high demand web framework which is used for making api  ",
},
{
    "id": 7,
    "title": " lets\'s   learn about iscan products",
    "content":"used in ai field for automatic detcetion of products for increasing the sales  ",
}
]

def home(request):
    
    
    html = ""
    for post in posts:
        html += f"""
            <div>
                <a href="/post/{post['id']}/">
                    <h1>{post["id"]} - {post["title"]}</h1>
                </a>
                <p>{post["content"]}</p>
            </div> 
        """
    
    return render(request,'home.html',{"posts":posts, "username":"router"})


def post(request,id):
    valid_id = False
    for post in posts:
        if post["id"] == id:
            your_post = post
            valid_id = True
            break
    if valid_id:
      
       return render(request,"post.html",{"your_post":your_post})
    else:
        return HttpResponseNotFound(f"post is anvailable")
    
    
def google(request,id):
    url = reverse('post',args=[id])
    
    return HttpResponseRedirect(url)
def google_1(request):
    return HttpResponseRedirect("https://www.google.com/")
def hero (request):
    return render(request,"base.html")