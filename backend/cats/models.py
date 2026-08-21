"""Models for cats."""

from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Achievement(models.Model):
    """Cats achivements model."""

    name = models.CharField(max_length=64)

    def __str__(self):
        """Return string representation of Cat."""
        return self.name


class Cat(models.Model):
    """Cat model."""

    name = models.CharField(max_length=16)
    color = models.CharField(max_length=16)
    birth_year = models.IntegerField()
    owner = models.ForeignKey(
        User, related_name='cats',
        on_delete=models.CASCADE,
    )
    achievements = models.ManyToManyField(Achievement,
                                          through='AchievementCat')
    image = models.ImageField(
        upload_to='cats/images/',
        null=True,
        default=None,
    )

    def __str__(self):
        """Return string representation of Cat."""
        return self.name


class AchievementCat(models.Model):
    """AchievementCat intermediate model for Cat and Achievement."""

    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)
    cat = models.ForeignKey(Cat, on_delete=models.CASCADE)

    def __str__(self):
        """Return string representation of the cat's achievement."""
        return f'{self.achievement} {self.cat}'
