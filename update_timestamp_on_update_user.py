
from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.utils import timezone

from ..models import User ## in be in shekl doroste import beshe ya az get_user_model estefade beshe?

# سیگنال برای مدیریت خودکار updated_at
@receiver(pre_save, sender=User)
def update_timestamp_on_update(sender, instance: User, **kwargs):
  # print('************************************')
  # print(kwargs)
  # print('************************************')
  # print(sender)
  # print(instance)
  # print(instance.date_joined)
  # print(instance.updated_at)
  # aya inja momkene dochacre race condition shim ?
  # agar chand containr bashe chi?
  if instance.pk:  # اگر رکورد از قبل در دیتابیس وجود داشته باشد (یعنی آپدیت است)
    instance.updated_at = timezone.now()
  else:  # اگر رکورد جدید باشد
    instance.updated_at = None  # ehtemalan in khat ro nemikhaym



  # updatde_fields besiar moheme inja , check konam bebinam dastanesh chie

  # bayad zekr konam ke agar ba query update() berooze resani shod ya har tarighi signals seda zade nemishe , in updated_at bayad be rooz resani beshe
  # agar dar projbe be history taghirat niaz dashtim , ya be inke ki faghat taghir dade , rajebesh fekr konim 
  # pip instgall django-history mitoone yek option bashe
  # Ideal : ki dar che zamani che chiz hayari az che meghdari be che meghdari taghir dade hast. (race condition faramoosh nashe)
