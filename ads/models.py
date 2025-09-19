from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)

    # slug = models.SlugField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    IRAN_CITIES = [
        ('abadan', 'آبادان'),
        ('abadeh', 'آباده'),
        ('abyek', 'آبیک'),
        ('ahvaz', 'اهواز'),
        ('ajabshir', 'عجب‌شیر'),
        ('arak', 'اراک'),
        ('ardabil', 'اردبیل'),
        ('arsanjan', 'ارسنجان'),
        ('asaluyeh', 'عسلویه'),
        ('azarshahr', 'آذرشهر'),
        ('babolsar', 'بابلسر'),
        ('bandarabbas', 'بندرعباس'),
        ('bandarlengeh', 'بندرلنگه'),
        ('bojnurd', 'بجنورد'),
        ('borujerd', 'بروجرد'),
        ('bushehr', 'بوشهر'),
        ('birjand', 'بیرجند'),
        ('bukan', 'بوکان'),
        ('chabahar', 'چابهار'),
        ('damghan', 'دامغان'),
        ('dezful', 'دزفول'),
        ('divandarreh', 'دیواندره'),
        ('esfarayen', 'اسفراین'),
        ('fasa', 'فسا'),
        ('gorgan', 'گرگان'),
        ('hamadan', 'همدان'),
        ('ilam', 'ایلام'),
        ('iranshahr', 'ایرانشهر'),
        ('isfahan', 'اصفهان'),
        ('jahrom', 'جهرم'),
        ('jiroft', 'جیرفت'),
        ('karaj', 'کرج'),
        ('kashan', 'کاشان'),
        ('kerman', 'کرمان'),
        ('kermanshah', 'کرمانشاه'),
        ('khorramabad', 'خرم‌آباد'),
        ('khoy', 'خوی'),
        ('lahijan', 'لاهیجان'),
        ('maragheh', 'مراغه'),
        ('marvdasht', 'مرودشت'),
        ('mashhad', 'مشهد'),
        ('miandoab', 'میاندوآب'),
        ('minab', 'میناب'),
        ('najafabad', 'نجف‌آباد'),
        ('nishapur', 'نیشابور'),
        ('orumiyeh', 'ارومیه'),
        ('qazvin', 'قزوین'),
        ('qom', 'قم'),
        ('rasht', 'رشت'),
        ('sabzevar', 'سبزوار'),
        ('sanandaj', 'سنندج'),
        ('sari', 'ساری'),
        ('semnan', 'سمنان'),
        ('shahrekord', 'شهرکرد'),
        ('shiraz', 'شیراز'),
        ('tabriz', 'تبریز'),
        ('tehran', 'تهران'),
        ('yazd', 'یزد'),
        ('zanjan', 'زنجان'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.FloatField()
    city = models.CharField(choices=IRAN_CITIES, max_length=100)
    description = models.TextField()
    content = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
