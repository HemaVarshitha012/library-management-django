from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.db.models import CheckConstraint, Q, F

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    class Meta:
        verbose_name_plural = "Categories"
    def __str__(self):
        return self.name
class Author(models.Model):
    name = models.CharField(max_length=100, unique = True)
    def __str__(self):
        return self.name
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(
        Author,
        on_delete= models.PROTECT,
        related_name= "books"
    )
    isbn = models.CharField(
        max_length= 13,
        unique=True,
        verbose_name="ISBN",
        validators=[
            RegexValidator(
                regex=r'^\d{10}(\d{3})?$',
                message="The ISBN must be 10 or 13 digits"
            )
        ]
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="books"
    )
    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)
    
    is_active = models.BooleanField(default=True)
    date_added = models.DateField(auto_now_add=True)
    
    def clean(self):
        if self.available_copies <0:
                raise ValidationError("Number of copies cannot be negitive")
        if self.available_copies > self.total_copies:
                raise ValidationError("Available copies cannot exceed total copies")
    
        
    @property
    def is_available(self):
            return self.available_copies > 0
        
    #updated based on the remaining models
    @property
    def borrowed_copies(self):
        return self.total_copies - self.available_copies
    
    def update_availability(self):
        from transactions.models import BorrowRecord
        currently_borrowed = self.borrow_records.filter(
            return_date__isnull= True
        ).count()
        self.available_copies = self.total_copies - currently_borrowed
        self.save()
    
    class Meta:
        constraints = [
            CheckConstraint(check=Q(available_copies__gte=0),
                            name='avilable_non_negative'),
            CheckConstraint(check=Q(available_copies__lte= F("total_copies")),
                            name ='avilable_lte_total'),
        ]
        ordering = ["title",]
    
    def __str__(self):
            return f"{self.title} = {self.author.name}"
        
        
    