"""
Person models demonstrating single inheritance.
"""
from django.db import models
from .base import LivingBeing


class Person(LivingBeing):
    """
    Person model - inherits from LivingBeing (single inheritance).
    """
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(null=True, blank=True)
    nationality = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = 'persons'
        verbose_name = 'Person'
        verbose_name_plural = 'Persons'

    def get_display_name(self):
        """
        Implementation of abstract method from BaseEntity.
        """
        return f"{self.name} ({self.email})"

    def get_type(self):
        """
        Implementation of abstract method from LivingBeing.
        """
        return "person"

    def get_full_info(self):
        """
        Get complete information about the person.
        """
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'age': self.age,
            'gender': self.gender,
            'phone': self.phone,
            'address': self.address,
            'nationality': self.nationality,
            'is_active': self.is_active,
        }


class Employee(Person):
    """
    Employee model - inherits from Person (demonstrating inheritance chain).
    """
    employee_id = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    hire_date = models.DateField()

    class Meta:
        db_table = 'employees'
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'

    def get_display_name(self):
        """
        Override parent's implementation.
        """
        return f"{self.name} - {self.employee_id} ({self.position})"

    def get_employee_info(self):
        """
        Get employee-specific information.
        """
        return {
            **self.get_full_info(),
            'employee_id': self.employee_id,
            'department': self.department,
            'position': self.position,
            'hire_date': self.hire_date,
        }


class Customer(Person):
    """
    Customer model - inherits from Person (demonstrating inheritance chain).
    """
    customer_id = models.CharField(max_length=50, unique=True)
    membership_level = models.CharField(
        max_length=20,
        choices=[
            ('bronze', 'Bronze'),
            ('silver', 'Silver'),
            ('gold', 'Gold'),
            ('platinum', 'Platinum'),
        ],
        default='bronze'
    )
    loyalty_points = models.IntegerField(default=0)
    registration_date = models.DateField(auto_now_add=True)

    class Meta:
        db_table = 'customers'
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'

    def get_display_name(self):
        """
        Override parent's implementation.
        """
        return f"{self.name} - {self.customer_id} ({self.membership_level})"

    def add_loyalty_points(self, points):
        """
        Add loyalty points to customer.
        """
        self.loyalty_points += points
        self.save()

    def get_customer_info(self):
        """
        Get customer-specific information.
        """
        return {
            **self.get_full_info(),
            'customer_id': self.customer_id,
            'membership_level': self.membership_level,
            'loyalty_points': self.loyalty_points,
            'registration_date': self.registration_date,
        }

