from django.shortcuts import render, redirect
from .models import Comment, Post, User,Category

# 1. الصفحة الرئيسية
def main_view(request):
    return render(request, 'main.html')

# 2. صفحة عرض كل المستخدمين
def users_list(request):
    users = User.objects.all()
    return render(request, 'users.html', {'users': users})

# 3. صفحة عرض عناوين المقالات
def blogs_list(request):
    posts = Post.objects.all()
    return render(request, 'blogs.html', {'posts': posts})

# 4. صفحة عرض التصنيفات
def categories_list(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

# 5. صفحة عرض كل التعليقات
def comments_list(request):
    comments = Comment.objects.all()
    return render(request, 'comments.html', {'comments': comments})
# 6.  صفحة تقاصيل المقال
def blog_details(request, id):
    post = Post.objects.get(id=id)
    return render(request, 'blogdetails.html', {'post': post})


# 7. صفحة إضافة تعليق جديد
def add_comment(request):
    if request.method == "POST":
        p_id = request.POST.get('post_id')
        u_id = request.POST.get('user_id')  # هذا السطر يسحب الرقم اللي كتبته
        txt = request.POST.get('content')

        # التعديل هنا: نستخدم user_id=u_id بدلاً من user=request.user
        Comment.objects.create(
            post_id=p_id,
            user_id=u_id,
            content=txt
        )
        return redirect('comments')

    return render(request, 'add_comment.html')
    # لعرض قائمة المقالات في صفحة الإضافة
    all_posts = Post.objects.all()
    return render(request, 'add_comment.html', {'posts': all_posts})