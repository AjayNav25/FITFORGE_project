import urllib.request

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from api.models import Product, ProductImage

TSHIRT = "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab"
TSHIRT_GRAPHIC = "https://images.unsplash.com/photo-1503341504253-dff4815485f1"
TANK = "https://images.unsplash.com/photo-1550345332-09e3ac987658"
HOODIE = "https://images.unsplash.com/photo-1556821840-3a63f95609a7"
JACKET = "https://images.unsplash.com/photo-1591047139829-d91aecb6caea"
VEST = "https://images.unsplash.com/photo-1548126032-079a0fb0099d"
JOGGERS = "https://images.unsplash.com/photo-1552902865-b72c031ac5ea"
LEGGINGS = "https://images.unsplash.com/photo-1518310383802-640c2de311b2"
SHORTS = "https://images.unsplash.com/photo-1594381898411-846e7d193883"
BRA = "https://images.unsplash.com/photo-1518611012118-696072aa579a"
POLO = "https://images.unsplash.com/photo-1626497764746-6dc36546b388"
SNEAKERS = "https://images.unsplash.com/photo-1549298916-b41d501d3772"
RUNNING_SHOES = "https://images.unsplash.com/photo-1600185365483-26d7a4cc7519"
BASKETBALL_SHOES = "https://images.unsplash.com/photo-1600269452121-4f2416e55c28"
WATCH_CHRONO = "https://images.unsplash.com/photo-1524805444758-089113d48a6d"
WATCH_SPORT = "https://images.unsplash.com/photo-1523170335258-f5ed11844a49"

PRODUCTS = [
    dict(name="FitForge Classic Crew T-Shirt", price=499, quantity=150, color="White", size="M", discount=0,
         description="A breathable cotton crew-neck tee built for everyday training and casual wear.",
         image_url=TSHIRT),
    dict(name="FitForge Performance T-Shirt", price=599, quantity=120, color="Black", size="L", discount=10,
         description="Moisture-wicking performance fabric that keeps you cool during intense workouts.",
         image_url=TSHIRT_GRAPHIC),
    dict(name="FitForge Performance Man T-Shirt", price=999, quantity=100, color="Navy", size="XL", discount=0,
         description="Premium stretch-fit tee designed for maximum range of motion at the gym.",
         image_url=TSHIRT),
    dict(name="Oversized Gym T-Shirt", price=1199, quantity=100, color="Grey", size="L", discount=15,
         description="Relaxed oversized fit t-shirt with dropped shoulders for a street-style gym look.",
         image_url=TSHIRT_GRAPHIC),
    dict(name="Compression Training Tank", price=799, quantity=90, color="Red", size="M", discount=0,
         description="Sleeveless compression tank that supports muscles during high-intensity sets.",
         image_url=TANK),
    dict(name="Dry-Fit Racerback Tank", price=699, quantity=110, color="Blue", size="S", discount=5,
         description="Lightweight racerback tank with quick-dry mesh panels for hot yoga sessions.",
         image_url=TANK),
    dict(name="Performance Zip-Up Hoodie", price=1899, quantity=80, color="Charcoal", size="L", discount=0,
         description="Fleece-lined zip hoodie for warm-ups and cool-downs before and after training.",
         image_url=HOODIE),
    dict(name="Pullover Training Hoodie", price=1699, quantity=85, color="Maroon", size="XL", discount=10,
         description="Cotton-blend pullover hoodie with a kangaroo pocket, built for comfort off the mat.",
         image_url=HOODIE),
    dict(name="Track Jacket Lightweight", price=1499, quantity=70, color="Green", size="M", discount=0,
         description="Windproof lightweight track jacket ideal for outdoor runs and morning jogs.",
         image_url=JACKET),
    dict(name="Puffer Training Vest", price=1999, quantity=60, color="Black", size="L", discount=0,
         description="Insulated puffer vest that keeps your core warm without restricting arm movement.",
         image_url=VEST),
    dict(name="Flex Training Joggers", price=1299, quantity=130, color="Grey", size="M", discount=0,
         description="Tapered joggers with four-way stretch fabric for squats, lunges, and everything between.",
         image_url=JOGGERS),
    dict(name="Compression Running Tights", price=1099, quantity=95, color="Black", size="S", discount=5,
         description="Full-length compression tights that reduce muscle fatigue on long runs.",
         image_url=LEGGINGS),
    dict(name="Performance Gym Shorts", price=899, quantity=140, color="Navy", size="M", discount=0,
         description="Two-in-one gym shorts with built-in compression liner and side pockets.",
         image_url=SHORTS),
    dict(name="Mesh Basketball Shorts", price=749, quantity=100, color="Orange", size="L", discount=0,
         description="Breathable mesh shorts with a relaxed fit, built for court speed and agility.",
         image_url=SHORTS),
    dict(name="High-Waist Yoga Leggings", price=1399, quantity=110, color="Purple", size="S", discount=10,
         description="Squat-proof high-waist leggings with a hidden waistband pocket.",
         image_url=LEGGINGS),
    dict(name="Seamless Sports Bra", price=899, quantity=100, color="Pink", size="M", discount=0,
         description="Medium-support seamless sports bra designed for all-day comfort.",
         image_url=BRA),
    dict(name="Thermal Base Layer Top", price=1599, quantity=75, color="Beige", size="L", discount=0,
         description="Insulating thermal base layer that regulates temperature in cold-weather training.",
         image_url=TSHIRT),
    dict(name="Windbreaker Running Jacket", price=1799, quantity=65, color="Yellow", size="M", discount=0,
         description="Packable windbreaker with reflective trims for low-visibility evening runs.",
         image_url=JACKET),
    dict(name="Athletic Polo Shirt", price=999, quantity=90, color="White", size="L", discount=0,
         description="Structured polo shirt with stretch fabric, sharp enough for the clubhouse.",
         image_url=POLO),
    dict(name="Cropped Training Hoodie", price=1299, quantity=80, color="Black", size="S", discount=0,
         description="Cropped fit hoodie with ribbed cuffs, made for studio classes and street wear alike.",
         image_url=HOODIE),
    dict(name="FitForge Runner Sneakers", price=2999, quantity=60, color="White", size="UK 8", discount=0,
         description="Cushioned running sneakers with breathable mesh upper for daily training runs.",
         image_url=RUNNING_SHOES),
    dict(name="Cross-Trainer Gym Shoes", price=3499, quantity=55, color="Black", size="UK 9", discount=10,
         description="Stable flat-soled trainers built for lifting, HIIT, and multi-directional workouts.",
         image_url=SNEAKERS),
    dict(name="Trail Running Shoes", price=3799, quantity=50, color="Grey", size="UK 10", discount=0,
         description="Rugged grip outsole trail shoes designed for off-road runs and uneven terrain.",
         image_url=RUNNING_SHOES),
    dict(name="High-Top Basketball Shoes", price=4299, quantity=40, color="Red", size="UK 9", discount=0,
         description="Ankle-support high-tops with responsive cushioning for court speed and jumps.",
         image_url=BASKETBALL_SHOES),
    dict(name="FitForge Smart Sports Watch", price=5999, quantity=45, color="Black", size="44mm", discount=0,
         description="Rugged sports watch with heart-rate tracking, built to survive every workout.",
         image_url=WATCH_SPORT),
    dict(name="Classic Chrono Watch", price=4499, quantity=35, color="Silver", size="42mm", discount=5,
         description="Stainless steel chronograph watch with a minimalist dial for everyday wear.",
         image_url=WATCH_CHRONO),
]


def _fetch_image(url: str, name: str) -> ContentFile:
    request = urllib.request.Request(
        f"{url}?w=600&h=600&fit=crop&q=80",
        headers={"User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        data = response.read()
    filename = "".join(c if c.isalnum() else "_" for c in name).lower() + ".jpg"
    return ContentFile(data, name=filename)


class Command(BaseCommand):
    help = "Seed the database with sample products, each with a real product photo."

    def handle(self, *args, **options):
        created = 0
        updated = 0
        for index, data in enumerate(PRODUCTS, start=1):
            sku = f"FF-{index:03d}"
            product, was_created = Product.objects.get_or_create(
                sku=sku,
                defaults=dict(
                    name=data["name"],
                    price=data["price"],
                    quantity=data["quantity"],
                    description=data["description"],
                    discount=data["discount"],
                    color=data["color"],
                    size=data["size"],
                    is_active=True,
                ),
            )

            if product.images.exists():
                continue

            image_file = _fetch_image(data["image_url"], data["name"])
            ProductImage.objects.create(product=product, image=image_file, is_primary=True)

            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(self.style.SUCCESS(
            f"Seeded {created} new product(s), added images for {updated} existing product(s). "
            f"Total products in DB: {Product.objects.count()}"
        ))
