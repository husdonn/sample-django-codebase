"""
Animal models demonstrating single inheritance.
"""
from django.db import models
from .base import LivingBeing


class Animal(LivingBeing):
    """
    Animal model - inherits from LivingBeing (single inheritance).
    """
    species = models.CharField(max_length=100)
    breed = models.CharField(max_length=100, blank=True, null=True)
    color = models.CharField(max_length=50, blank=True, null=True)
    weight = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    animal_type = models.CharField(
        max_length=20,
        choices=[
            ('mammal', 'Mammal'),
            ('bird', 'Bird'),
            ('reptile', 'Reptile'),
            ('fish', 'Fish'),
            ('amphibian', 'Amphibian'),
        ],
        default='mammal'
    )

    class Meta:
        db_table = 'animals'
        verbose_name = 'Animal'
        verbose_name_plural = 'Animals'

    def get_display_name(self):
        """
        Implementation of abstract method from BaseEntity.
        """
        return f"{self.name} ({self.species})"

    def get_type(self):
        """
        Implementation of abstract method from LivingBeing.
        """
        return "animal"

    def get_full_info(self):
        """
        Get complete information about the animal.
        """
        return {
            'id': self.id,
            'name': self.name,
            'species': self.species,
            'breed': self.breed,
            'age': self.age,
            'gender': self.gender,
            'color': self.color,
            'weight': self.weight,
            'animal_type': self.animal_type,
            'is_active': self.is_active,
        }


class Pet(Animal):
    """
    Pet model - inherits from Animal (demonstrating inheritance chain).
    """
    owner_name = models.CharField(max_length=100)
    owner_contact = models.CharField(max_length=20)
    microchip_id = models.CharField(max_length=50, unique=True, null=True, blank=True)
    vaccination_status = models.BooleanField(default=False)
    last_vet_visit = models.DateField(null=True, blank=True)

    class Meta:
        db_table = 'pets'
        verbose_name = 'Pet'
        verbose_name_plural = 'Pets'

    def get_display_name(self):
        """
        Override parent's implementation.
        """
        return f"{self.name} ({self.species}) - Owner: {self.owner_name}"

    def update_vaccination_status(self, status):
        """
        Update vaccination status.
        """
        self.vaccination_status = status
        self.save()

    def get_pet_info(self):
        """
        Get pet-specific information.
        """
        return {
            **self.get_full_info(),
            'owner_name': self.owner_name,
            'owner_contact': self.owner_contact,
            'microchip_id': self.microchip_id,
            'vaccination_status': self.vaccination_status,
            'last_vet_visit': self.last_vet_visit,
        }


class WildAnimal(Animal):
    """
    WildAnimal model - inherits from Animal (demonstrating inheritance chain).
    """
    habitat = models.CharField(max_length=100)
    conservation_status = models.CharField(
        max_length=30,
        choices=[
            ('least_concern', 'Least Concern'),
            ('near_threatened', 'Near Threatened'),
            ('vulnerable', 'Vulnerable'),
            ('endangered', 'Endangered'),
            ('critically_endangered', 'Critically Endangered'),
            ('extinct_in_wild', 'Extinct in the Wild'),
            ('extinct', 'Extinct'),
        ],
        default='least_concern'
    )
    location_found = models.CharField(max_length=200, blank=True, null=True)
    tracking_id = models.CharField(max_length=50, unique=True, null=True, blank=True)

    class Meta:
        db_table = 'wild_animals'
        verbose_name = 'Wild Animal'
        verbose_name_plural = 'Wild Animals'

    def get_display_name(self):
        """
        Override parent's implementation.
        """
        return f"{self.name} ({self.species}) - {self.conservation_status}"

    def is_endangered(self):
        """
        Check if animal is endangered.
        """
        return self.conservation_status in ['endangered', 'critically_endangered']

    def get_wild_animal_info(self):
        """
        Get wild animal-specific information.
        """
        return {
            **self.get_full_info(),
            'habitat': self.habitat,
            'conservation_status': self.conservation_status,
            'location_found': self.location_found,
            'tracking_id': self.tracking_id,
            'is_endangered': self.is_endangered(),
        }

