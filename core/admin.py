"""
Django admin configuration for core app models.
"""
from django.contrib import admin
from core.models import Person, Employee, Customer, Animal, Pet, WildAnimal


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    """
    Admin configuration for Person model.
    """
    list_display = ('id', 'name', 'email', 'age', 'nationality', 'is_active', 'created_at')
    list_filter = ('is_active', 'gender', 'nationality')
    search_fields = ('name', 'email', 'phone')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    """
    Admin configuration for Employee model.
    """
    list_display = ('id', 'name', 'employee_id', 'department', 'position', 'email', 'is_active')
    list_filter = ('is_active', 'department', 'position')
    search_fields = ('name', 'email', 'employee_id')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    """
    Admin configuration for Customer model.
    """
    list_display = ('id', 'name', 'customer_id', 'membership_level', 'loyalty_points', 'email', 'is_active')
    list_filter = ('is_active', 'membership_level')
    search_fields = ('name', 'email', 'customer_id')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at', 'registration_date')


@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    """
    Admin configuration for Animal model.
    """
    list_display = ('id', 'name', 'species', 'breed', 'animal_type', 'age', 'is_active', 'created_at')
    list_filter = ('is_active', 'animal_type', 'gender')
    search_fields = ('name', 'species', 'breed')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    """
    Admin configuration for Pet model.
    """
    list_display = ('id', 'name', 'species', 'owner_name', 'vaccination_status', 'is_active')
    list_filter = ('is_active', 'animal_type', 'vaccination_status')
    search_fields = ('name', 'species', 'owner_name', 'microchip_id')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(WildAnimal)
class WildAnimalAdmin(admin.ModelAdmin):
    """
    Admin configuration for WildAnimal model.
    """
    list_display = ('id', 'name', 'species', 'conservation_status', 'habitat', 'is_active')
    list_filter = ('is_active', 'conservation_status', 'animal_type')
    search_fields = ('name', 'species', 'tracking_id', 'location_found')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

