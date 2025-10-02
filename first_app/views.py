from django.shortcuts import render, get_object_or_404

from first_app.models import Shop, About, Blog


# Create your views here.
def index(request):
    return render(request, "index.html")


def about(request):
    accAbout = About.objects.all()
    dict = {
        'title': "About",
        'accAbout': accAbout,
    }
    return render(request, "about.html", context=dict)


def about_detail(request, pk):
    abouts = About.objects.all()
    about = get_object_or_404(About, pk=pk)
    dict = {
        'title': "About",
        'about': about,
        'abouts': abouts,
    }
    return render(request, "about_detail.html", context=dict)


def blog(request):
    accBlog = Blog.objects.all()
    dict = {
        'title': "Blog",
        'accBlog': accBlog,
    }
    return render(request, "blog.html", context=dict)


def blog_detail(request, pk):
    blogs = Blog.objects.all()
    blog = get_object_or_404(Blog, pk=pk)
    dict = {
        'title': "Blog",
        'blog': blog,
        'blogs': blogs,
    }
    return render(request, "blog_detail.html", context=dict)


def cart(request):
    shops = Shop.objects.all()
    return render(request, 'cart.html', {'shops': shops})


def checkout(request):
    return render(request, "checkout.html")


def contact(request):
    return render(request, "contact.html")


def services(request):
    return render(request, "services.html")


def shop(request):
    accShop = Shop.objects.all()
    dict = {
        'title': "Shop",
        'accShop': accShop,
    }
    return render(request, "shop.html", context=dict)


def shop_detail(request, pk):
    shops = Shop.objects.all()
    shop = get_object_or_404(Shop, pk=pk)
    dict = {
        'title': "Shop",
        'shop': shop,
        'shops': shops,
    }
    return render(request, "shop_detail.html", context=dict)


def thankyou(request):
    return render(request, "thankyou.html")
