from django.http import HttpResponse
from.models import Question
from django.template import loader

# Create your views here.
def index(request):
    latest_question_list= Question.objects.all()
    template_name = 'ride/index.html'
    template = loader.get_template(template_name)
    context ={'latest_question_list':latest_question_list}
    return HttpResponse (template.render(context,request))



    print(latest_question_list)
    #print([question.question_text for question in latest_question_list])
    #print(", ".join([question.question_text for question in latest_question_list]))
    #return HttpResponse("Hello, world. You're at the templates.")
    #return HttpResponse("Hello, world. You're at the polls index.")
def detail(request, question_id):
    return HttpResponse(f"ypu are looking at questions{question_id}.")

def results(request, question_id):
    return HttpResponse(f"you are looking  the result{question_id}.")

def votes(request, question_id):
    return HttpResponse(f"You are voting on question{question_id}.")
