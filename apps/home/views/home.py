from datetime import timedelta

from django.views import View
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.utils import timezone

from apps.accounts.models import User
from ..models import Person


from django.db import connection, reset_queries
from django.utils.decorators import method_decorator

def debugger(func):
    def wrapper(*args, **kwargs):
        reset_queries()
        value = func(*args, **kwargs)
        queries = len(connection.queries)
        print("*"*50)
        print(queries)
        print(connection.queries)
        return value
    return wrapper

# dar View az hamin gettext lazy estefade mishe? aslan farghe lazy ba gheyre lazy chie?

@method_decorator(debugger, name='get') # dispatch , setup ina chejurie?
class HomeView(View):

    http_method_names = ('get',)

    def get(self, request: HttpRequest, /):
        # result = 10 / 0
        # return HttpResponse(result)
        # raise Exception('HAHA')
        print(request.path)
        print(request.path_info)
        print(request.resolver_match)

        # person = Person.objects.first()
        # print(person)
        # person2 = Person.objects.last()
        # print(person2)
        persons = Person.objects.all()
        # print(persons)
        context = {
            'persons': {},
        }
        person = list(persons)

        persons[0].updated_at=(timezone.now() - timedelta(days=5))
        persons[0].created_at=(timezone.now() - timedelta(days=5))
        persons[0].name = 'JOOON'

        # Person.objects.bulk_update(persons, ['name', 'updated_at', 'created_at'])
        # Person.objects.filter(id=1).update(name='Babi')

        # p1 = Person.objects.get(id=1)
        # p1.name = 'VVV3'
        # p1.created_at = (timezone.now() - timedelta(days=5))
        # p1.updated_at = (timezone.now() - timedelta(days=5))
        # p1.save(update_fields=['name', 'updated_at', 'created_at'])

        # # dadan created_at updated_at dar har 2 halat?

        # p2 = Person(name='Bobo', age=30, email='soso@soso.com')
        # print(p2.uuid)
        # print(type(p2.uuid))

        #Person.objects.filter(id=1).update(updated_at=(timezone.now() - timedelta(10)), created_at=(timezone.now() - timedelta(days=10)))

        return render(request, 'home/home.html', context)
