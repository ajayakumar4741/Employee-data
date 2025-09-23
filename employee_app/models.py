from django.db import models

# Create your models here.

class Records(models.Model):
    employee_name = models.CharField(max_length=20)
    employee_id = models.IntegerField()
    department = models.CharField(max_length=20)
    company_name = models.CharField(max_length=20)
    joining_year = models.IntegerField()
    salary = models.IntegerField()
    bonus = models.IntegerField()
    
    @property
    def total_annual_salary(self):
        return (self.salary * 12) + (self.salary * self.bonus * 12 / 100)

    # @property
    # def grade(self):
    #     total = self.total_annual_salary
    #     if total >= 1000000:
    #         return 'A'
    #     elif 700000 <= total <= 1000000:
    #         return 'B'
    #     elif 500000 <= total < 700000:
    #         return 'C'
    #     elif 300000 <= total < 500000:
    #         return 'D'
    #     else:
    #         return 'E'
    @property
    def grade(self):
        total = self.total_annual_salary
        if total >= 1000000:
            return 'A'
        elif total in range(700000,1000000):
            return 'B'
        elif total in range(500000,700000):
            return 'C'
        elif total in range(300000,500000):
            return 'D'
        else:
            return 'E'
    
    class Meta:
        verbose_name_plural = 'Records'
    
    def __str__(self):
        return(f'{self.employee_name}')
    