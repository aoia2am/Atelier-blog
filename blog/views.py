from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from .models import Post, Profile
from django.contrib.auth.mixins import UserPassesTestMixin

# 1. ホーム画面
class HomeView(TemplateView):
    template_name = 'blog/home.html'

# 2. ブログ一覧
class PostListView(LoginRequiredMixin,ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        queryset = Post.objects.filter(author=self.request.user)
        category=self.request.GET.get('category')

        if category:
            queryset=queryset.filter(category=category)

        sort=self.request.GET.get('sort')
        if sort=='old':
            queryset=queryset.order_by('created_at')
        else:
            queryset=queryset.order_by('-created_at')

        return queryset
        # return Post.objects.filter(author=self.request.user).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['categories']=Post.CATEGORY_CHOICES
        context['current_category']=self.request.GET.get('category')
        context['current_sort']=self.request.GET.get('sort')
        return context

# 3. ブログ詳細
class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name='post'
    def get_queryset(self):
        # ログインしているユーザーの投稿だけに絞り込む
        return Post.objects.filter(author=self.request.user)

# 4. ブログ投稿 (ログイン必須)
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = 'blog/post_form.html'
    fields = ['title', 'content', 'image', 'category']
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
        form.instance.author = self.request.user # 投稿者をログインユーザーに固定
        return super().form_valid(form)

# 5. ブログ編集 (ログイン必須)
class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    template_name = 'blog/post_form.html'
    fields = ['title', 'content', 'image', 'category']
    success_url = reverse_lazy('post_list')

# 6. ブログ削除 (ログイン必須)
class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('post_list')

# 7. プロフィールページ
class ProfileView(DetailView):
    model = User
    template_name = 'blog/profile.html'
    slug_field = 'username'
    slug_url_kwarg = 'username'
    context_object_name = 'profile_user'

class ProfileUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model=Profile
    template_name='blog/profile_form.html'
    fields=['bio','avatar','x_url','instagram_url','email_adress']

    def get_success_url(self):
        return reverse_lazy('profile',kwargs={'username':self.request.user.username})
    
    def test_func(self):
        profile=self.get_object()
        return self.request.user == profile.user