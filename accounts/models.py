from django.db import models

class details(models.Model):
	name=models.CharField(max_length=255)
	sex=models.CharField(max_length=1)
	roll_number=models.CharField(max_length=20)
	first_semister_results=models.IntegerField(null=True)
	second_semister_results=models.IntegerField(null=True)
	backloks=models.IntegerField(null=True)
	def __str__(self):
		return self.name

