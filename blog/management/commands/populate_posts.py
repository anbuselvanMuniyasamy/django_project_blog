from typing import Any
from django.core.management.base import BaseCommand
from blog.models import Post, Category
import random

class Command(BaseCommand):
    help = "This command inserts 20 post datas into the database."

    def handle(self, *args: Any, **options: Any):
        #deleting the entire data for add slug (we include the slug because no one will hack url)
        Post.objects.all().delete()
        
        titles = [
            "The Future of AI in Everyday Life",
            "10 Tips for Healthy Living",
            "Exploring the Wonders of Space",
            "Top 5 Programming Languages in 2025",
            "A Beginner’s Guide to Django",
            "Travel Guide: Hidden Gems of Europe",
            "Mastering Python for Data Science",
            "The Rise of Electric Vehicles",
            "How to Stay Productive Working From Home",
            "Blockchain Beyond Cryptocurrency",
            "Fitness Hacks for Busy People",
            "History of Ancient Civilizations",
            "Best Practices for Web Security",
            "Photography Tips for Beginners",
            "The Psychology of Motivation",
            "Gaming Trends to Watch This Year",
            "Mindfulness and Meditation Guide",
            "Building Your First Mobile App",
            "The Impact of Climate Change",
            "Investing Basics: A Starter Pack"
        ]

        contents = [
            "Artificial Intelligence is shaping industries from healthcare to education...",
            "Maintaining good health starts with small habits like balanced diet and exercise...",
            "Space exploration has always fascinated mankind, from Apollo to Mars missions...",
            "Developers should focus on Python, JavaScript, Go, Rust, and Kotlin in 2025...",
            "Django makes web development easier with built-in features like ORM and admin...",
            "Europe has countless hidden travel spots that remain unexplored by tourists...",
            "Data Science relies heavily on Python libraries like Pandas, Numpy, and Scikit-learn...",
            "Electric cars are becoming mainstream thanks to companies like Tesla and BYD...",
            "Remote work can be productive with proper planning and time management tools...",
            "Blockchain has applications in supply chain, healthcare, and voting systems...",
            "Even a 10-minute workout daily can improve strength and reduce stress levels...",
            "Ancient civilizations like Egypt, Greece, and India shaped our modern society...",
            "Web developers must follow security practices like HTTPS, input validation, and hashing...",
            "Beginners in photography should start with natural lighting and basic composition...",
            "Motivation depends on intrinsic and extrinsic factors that drive human behavior...",
            "From VR headsets to cloud gaming, technology is changing how we play...",
            "Mindfulness helps reduce anxiety and improves focus through meditation techniques...",
            "Mobile apps can be built using Flutter, React Native, or native development...",
            "Global warming leads to rising sea levels, extreme weather, and biodiversity loss...",
            "Investing early in stocks, bonds, and mutual funds builds long-term wealth..."
        ]

        img_urls = [
            "https://picsum.photos/seed/1/600/400",
            "https://picsum.photos/seed/2/600/400",
            "https://picsum.photos/seed/3/600/400",
            "https://picsum.photos/seed/4/600/400",
            "https://picsum.photos/seed/5/600/400",
            "https://picsum.photos/seed/6/600/400",
            "https://picsum.photos/seed/7/600/400",
            "https://picsum.photos/seed/8/600/400",
            "https://picsum.photos/seed/9/600/400",
            "https://picsum.photos/seed/10/600/400",
            "https://picsum.photos/seed/11/600/400",
            "https://picsum.photos/seed/12/600/400",
            "https://picsum.photos/seed/13/600/400",
            "https://picsum.photos/seed/14/600/400",
            "https://picsum.photos/seed/15/600/400",
            "https://picsum.photos/seed/16/600/400",
            "https://picsum.photos/seed/17/600/400",
            "https://picsum.photos/seed/18/600/400",
            "https://picsum.photos/seed/19/600/400",
            "https://picsum.photos/seed/20/600/400"
]   



        categories = Category.objects.all()
        for title, content, img in zip(titles, contents, img_urls):
            category = random.choice(categories)
            Post.objects.create(title=title, content=content, img_url=img, category=category)

        self.stdout.write(self.style.SUCCESS("✅ Completed! Inserted 20 posts."))
