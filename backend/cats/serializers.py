"""Serializers for Cats."""

import base64
import datetime as dt
import webcolors

from django.core.files.base import ContentFile
from rest_framework import serializers

from .models import Achievement, AchievementCat, Cat


class Hex2NameColor(serializers.Field):
    """Serializer field to convert HEX color codes to names and vice versa."""

    def to_representation(self, value):
        """Return the text value representation of the color."""
        return value

    def to_internal_value(self, data):
        """Convert the input HEX string to its corresponding color name."""
        try:
            data = webcolors.hex_to_name(data)
        except ValueError:
            raise serializers.ValidationError('Для этого цвета нет имени')
        return data


class AchievementSerializer(serializers.ModelSerializer):
    """Serializer for Achievement model."""

    achievement_name = serializers.CharField(source='name')

    class Meta:
        """Meta options for AchievementSerializer."""

        model = Achievement
        fields = ('id', 'achievement_name')


class Base64ImageField(serializers.ImageField):
    """Custom serializer field to handle Base64 encoded images."""

    def to_internal_value(self, data):
        """Convert Base64 string to a ContentFile object."""
        if isinstance(data, str) and data.startswith('data:image'):
            format, imgstr = data.split(';base64,')
            ext = format.split('/')[-1]

            data = ContentFile(base64.b64decode(imgstr), name='temp.' + ext)

        return super().to_internal_value(data)


class CatSerializer(serializers.ModelSerializer):
    """Serializer for Cat model with custom fields configuration."""

    achievements = AchievementSerializer(required=False, many=True)
    color = Hex2NameColor()
    age = serializers.SerializerMethodField()
    image = Base64ImageField(required=False, allow_null=True)
    image_url = serializers.SerializerMethodField(
        'get_image_url',
        read_only=True,
    )

    class Meta:
        """Meta options for CatSerializer."""

        model = Cat
        fields = (
            'id', 'name', 'color', 'birth_year', 'achievements',
            'owner', 'age', 'image', 'image_url',
        )
        read_only_fields = ('owner',)

    def get_image_url(self, obj):
        """Return the absolute URL of the cat image if it exists."""
        if obj.image:
            return obj.image.url
        return None

    def get_age(self, obj):
        """Calculate and return the cat's age based on birth year."""
        return dt.datetime.now().year - obj.birth_year

    def create(self, validated_data):
        """Create and return a new Cat instance with achievements."""
        if 'achievements' not in self.initial_data:
            cat = Cat.objects.create(**validated_data)
            return cat
        achievements = validated_data.pop('achievements')
        cat = Cat.objects.create(**validated_data)
        for achievement in achievements:
            current_achievement, status = Achievement.objects.get_or_create(
                **achievement,
            )
            AchievementCat.objects.create(
                achievement=current_achievement, cat=cat,
            )
        return cat

    def update(self, instance, validated_data):
        """Update and return an existing Cat instance."""
        instance.name = validated_data.get('name', instance.name)
        instance.color = validated_data.get('color', instance.color)
        instance.birth_year = validated_data.get(
            'birth_year', instance.birth_year,
        )
        instance.image = validated_data.get('image', instance.image)

        if 'achievements' not in validated_data:
            instance.save()
            return instance

        achievements_data = validated_data.pop('achievements')
        lst = []
        for achievement in achievements_data:
            current_achievement, status = Achievement.objects.get_or_create(
                **achievement,
            )
            lst.append(current_achievement)
        instance.achievements.set(lst)

        instance.save()
        return instance
