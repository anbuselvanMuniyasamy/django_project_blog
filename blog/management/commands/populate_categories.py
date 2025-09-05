from typing import Any
from django.core.management.base import BaseCommand
from blog.models import Category

class Command(BaseCommand):
    help = "This command inserts categories data to database."

    def handle(self, *args: Any, **options: Any):
        # Delete all old categories before inserting
     Category.objects.all().delete()

     categories = ['Sports', 'Technology', 'Studies', 'Food', 'Science']

     for category_name in categories:
            Category.objects.create(name=category_name)

     self.stdout.write(self.style.SUCCESS("✅ Completed! Inserted categories."))

