from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from transactions.models import BorrowRecord
from books.models import Book, Author, Category
from members.models import Member
from django.utils import timezone
from datetime import timedelta

class BorrowRecordTest(TestCase):
    def setUp(self):
        # Create all required objects
        self.author = Author.objects.create(name="Test Author")
        self.category = Category.objects.create(name="Test Category")
        self.book = Book.objects.create(
            title="Test Book",
            author=self.author,
            isbn="1234567890",
            category=self.category,
            total_copies=5,
            available_copies=5
        )
        self.member = Member.objects.create(
            first_name="John",
            last_name="Doe", 
            email="john@example.com",
            phone_number="9876543210"
        )
    
    def test_borrow_creation(self):
        # REAL DATA - no dots!
        borrow = BorrowRecord.objects.create(
            member=self.member,
            book=self.book,
            due_date=timezone.now().date() + timedelta(days=14)
        )
        self.assertEqual(borrow.status, BorrowRecord.Status.BORROWED)
    
    def test_overdue_calculation(self):
        borrow = BorrowRecord.objects.create(
            member=self.member,
            book=self.book,
            due_date=timezone.now().date() - timedelta(days=5)  # Past date
        )
        self.assertTrue(borrow.is_overdue)
        self.assertEqual(borrow.days_overdue, 5)