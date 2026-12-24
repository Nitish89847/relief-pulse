from django.contrib import admin

from distributions.models import Beneficiary, DistributionRecord

# Register your models here.

admin.site.register(DistributionRecord)
admin.site.register(Beneficiary)
