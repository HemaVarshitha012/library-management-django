from django.db import models
from django.utils import timezone
from datetime import timedelta
from django.core.exceptions import ValidationError

# Create your models here.
class BorrowRecord(models.Model):
    
    class Status(models.TextChoices):
        BORROWED = 'borrowed', 'Borrowed'
        RETURNED = 'returned', 'Returned'
        OVERDUE = 'overdue', 'Overdue'
    
    member = models.ForeignKey(
        'members.Member',
        on_delete=models.CASCADE,
        related_name="borrow_records"
    )
    book = models.ForeignKey(
        'books.Book',
        on_delete=models.CASCADE,
        related_name="borrow_records"
    )
    borrow_date = models.DateField(auto_now_add=True)
    due_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)
    
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default= Status.BORROWED
    )
    fine_amount = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0
    )
    fine_paid = models.BooleanField(default=False)
        
    def clean(self):
        if self.return_date and self.return_date < self.borrow_date:
            raise ValidationError("Return date cannot be before borrow date")
    
        if self.due_date and self.due_date < self.borrow_date:
            raise ValidationError("Due date cannot be before borrow date")


    
    def save(self, *args, **kwargs):
        if not self.due_date and not self.pk:
            self.due_date = timezone.now().date() + timedelta(days=14)
        
        if self.return_date:
            self.status = self.Status.RETURNED
            
        elif self.due_date and timezone.now().date() > self.due_date:
            self.status = self.Status.OVERDUE
        else:
            self.status = self.Status.BORROWED
        return super().save(*args, **kwargs)
    
    @property
    def is_overdue(self):
        if self.return_date:
            return False
        if self.due_date and timezone.now().date() > self.due_date:
            return True
        return False
     
    @property
    def days_overdue(self):
        if self.is_overdue:
            return (timezone.now().date() - self.due_date).days
        return 0
    
    def calculate_fine(self, daily_fine_rate=5):
        if self.is_overdue and not self.fine_paid:
            self.fine_amount = self.days_overdue * daily_fine_rate
            self.save()
        return self.fine_amount
    
    def renew(self, days=14):
        if self.return_date:
            raise ValueError("Cannot renew already returned book")
        if self.is_overdue:
            raise ValueError("Cannot renew overdue book. Pay the fine first")
        self.due_date += timedelta(days=days)
        self.save()
    
    def return_book(self):
        self.return_date = timezone.now().date()
        self.status = self.Status.RETURNED
        self.save()
    
    class Meta:
        ordering = ['-borrow_date']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['member', 'status']),
            models.Index(fields=['due_date', 'status']),
        ]
        
    def __str__(self):
        return  f"{self.member} - {self.book} {self.status}"