from django.db import models

from core.models import BaseModel


class Person(BaseModel):

	name = models.CharField(
		max_length=150,
    )
	age = models.PositiveSmallIntegerField()
	email = models.EmailField()
	image = models.ImageField( # max_length, upload to?
		null=True, # blank true mikhad?
		blank=True,
		#upload_to=''
	)

	def __str__(self):
		return self.name

	# class Meta :
	# 	ordering = ('-created_at',)