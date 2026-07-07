import os
import django
import requests
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from main.models import Category, Blogs

def create_sample_image(text, width=800, height=400, color=(100, 150, 200)):
    """Create a sample image with text"""
    img = Image.new('RGB', (width, height), color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fallback to basic text
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
    except:
        font = ImageFont.load_default()
    
    # Draw text centered
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    x = (width - text_width) // 2
    y = (height - text_height) // 2
    
    draw.text((x, y), text, fill=(255, 255, 255), font=font)
    
    return img

def populate_data():
    # Create categories
    categories_data = [
        ("Texnologiya", (100, 150, 200)),
        ("Dasturlash", (150, 100, 200)),
        ("Biznes", (200, 150, 100)),
        ("Ta'lim", (100, 200, 150)),
        ("Hayot", (200, 100, 150)),
        ("Sport", (150, 200, 200)),
        ("Sayohat", (200, 150, 150)),
        ("San'at", (180, 120, 220)),
    ]
    
    categories = []
    for cat_name, color in categories_data:
        cat, created = Category.objects.get_or_create(
            name=cat_name,
            defaults={'image': f'category/{cat_name.lower()}.jpg'}
        )
        if created:
            # Create and save category image
            img = create_sample_image(cat_name, color=color)
            img_path = f'media/category/{cat_name.lower()}.jpg'
            os.makedirs(os.path.dirname(img_path), exist_ok=True)
            img.save(img_path)
            
            # Update the image field
            cat.image.name = f'category/{cat_name.lower()}.jpg'
            cat.save()
            print(f"Created category: {cat_name}")
        categories.append(cat)
    
    # Create 10 blog posts
    blogs_data = [
        {
            "title": "Python dasturlash asoslari",
            "description": "Python dasturlash tilini o'rganishning eng yaxshi usullari va boshlang'ich bilimlar. Bu maqolada Python sintaksisi, o'zgaruvchilar, ma'lumot turlari va asosiy operatorlar haqida gaplashamiz.",
            "category": categories[1],
            "color": (100, 150, 200)
        },
        {
            "title": "Sun'iy intellekt kelajagi",
            "description": "Sun'iy intellekt texnologiyalari bugungi kunda qanday rivojlanmoqda va kelajakda insoniyatga qanday ta'sir ko'rsatishi mumkin. ML va DL texnologiyalari haqida to'liq ma'lumot.",
            "category": categories[0],
            "color": (150, 100, 200)
        },
        {
            "title": "Startap biznesini boshlash",
            "description": "O'z startapingizni qanday boshlash kerak? Investitsiya jalb qilish, jamani yig'ish va mahsulotni ishlab chiqish bo'yicha foydali maslahatlar.",
            "category": categories[2],
            "color": (200, 150, 100)
        },
        {
            "title": "Onlayn ta'lim afzalliklari",
            "description": "Onlayn ta'limning an'anaviy ta'lim ustidagi afzalliklari. Flexibility, qulaylik va keng imkoniyatlar haqida batafsil ma'lumot.",
            "category": categories[3],
            "color": (100, 200, 150)
        },
        {
            "title": "Web dasturlash zamonaviy texnologiyalari",
            "description": "React, Vue, Angular kabi zamonaviy JavaScript frameworklari va ularning afzalliklari. Frontend dasturlashning eng yangi tendensiyalari.",
            "category": categories[1],
            "color": (150, 200, 100)
        },
        {
            "title": "Sog'liqni saqlash muhimligi",
            "description": "Kundalik hayotda sog'liqni saqlashning muhim usullari. To'g'ri ovqatlanish, sport va uyqu rejimi haqida foydali maslahatlar.",
            "category": categories[4],
            "color": (200, 100, 150)
        },
        {
            "title": "Django framework bilan web sayt yaratish",
            "description": "Python Django frameworkidan foydalanib to'liq funksional web sayt qanday yaratiladi. Models, Views, Templates va URL routing haqida.",
            "category": categories[1],
            "color": (100, 100, 200)
        },
        {
            "title": "Moliyaviy mustaqillik siri",
            "description": "Moliyaviy mustaqillikka erishish uchun zarur bo'lgan asosiy qoidalarni. Investitsiya, jamg'arma va byudjetni boshqarish.",
            "category": categories[2],
            "color": (200, 200, 100)
        },
        {
            "title": "Ma'lumotlar bazasi asoslari",
            "description": "SQL va NoSQL ma'lumotlar bazalari haqida to'liq ma'lumot. PostgreSQL, MySQL va MongoDB ning afzalliklari va qo'llanilish sohalari.",
            "category": categories[0],
            "color": (100, 150, 150)
        },
        {
            "title": "Vaqt boshqaruvi mahorati",
            "description": "Kundalik ishlarda vaqtni samarali boshqarish texnikalari. Pomodoro, time blocking va boshqa samarali usullar.",
            "category": categories[4],
            "color": (150, 150, 200)
        },
    ]
    
    for i, blog_data in enumerate(blogs_data, 1):
        blog, created = Blogs.objects.get_or_create(
            title=blog_data["title"],
            defaults={
                'description': blog_data["description"],
                'category': blog_data["category"],
                'image': f'blogs/blog_{i}.jpg'
            }
        )
        
        if created:
            # Create and save blog image
            img = create_sample_image(blog_data["title"], color=blog_data["color"])
            img_path = f'media/blogs/blog_{i}.jpg'
            os.makedirs(os.path.dirname(img_path), exist_ok=True)
            img.save(img_path)
            
            # Update the image field
            blog.image.name = f'blogs/blog_{i}.jpg'
            blog.save()
            print(f"Created blog {i}: {blog_data['title']}")
    
    print("\n✅ Muvaffaqiyatli yakunlandi!")
    print(f"Jami kategoriyalar: {Category.objects.count()}")
    print(f"Jami bloglar: {Blogs.objects.count()}")

if __name__ == "__main__":
    populate_data()
