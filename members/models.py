from django.db import models
from django.core.validators import RegexValidator

# Create your models here.
class Member(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=10,
                                    blank=True,
                                    null=True,
                                    validators=[RegexValidator(
                                        regex=r'^[6789]\d{9}$',
                                        message="Write a valid phone number.")],
                                    help_text="add a valid phone number without an country code or 0")
    date_joined = models.DateField(auto_now_add=True)
    membership_active = models.BooleanField(default=True)
    
    
    max_borrow_limit = 5
    
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def current_borrows_count(self):
        return self.borrow_records.filter(return_date__isnull=True).count()
    
    @property
    def can_borrow_more(self):
        return (self.membership_active and self.current_borrows_count < self.max_borrow_limit)
    
    @property
    def current_borrows(self):
        return self.borrow_records.filter(return_date__isnull=True)
    
    @property
    def borrow_history(self):
        return self.borrow_records.all()
    
    class Meta:
        ordering = ['first_name', 'last_name']
        
    def __str__(self):
        return f"{self.first_name} {self.last_name}"