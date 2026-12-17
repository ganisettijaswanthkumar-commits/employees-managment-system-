from django .db import models

class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class skill(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)        
    department= models.ForeignKey(Department,on_delete=models.CASCADE,related_name='employees')
    skills = models.ManyToManyField(skill,related_name='employees')
    salary = models.IntegerField()

    def __str__(self):
        return self.name
