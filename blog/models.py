from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# --- Postモデル ---
class Post(models.Model):
    CATEGORY_CHOICES = [
        ('travel', '旅行'),
        ('food', '食'),
        ('music', '音楽'),
        ('theater', '劇'),
        ('art', '絵'),
        ('other', 'その他'),
    ]

    title = models.CharField(max_length=200, verbose_name="タイトル")
    content = models.TextField(verbose_name="本文")
    image = models.ImageField(upload_to='blog_pics/', blank=True, null=True, verbose_name="メイン画像")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other', verbose_name="カテゴリー")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="作者")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="投稿日")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新日")

    def __str__(self):
        return self.title


# --- Profileモデル ---
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True, verbose_name="自己紹介")
    avatar = models.ImageField(upload_to='profile_pics/', default='default.jpg', verbose_name="プロフィール画像")

    # ユーザーが自分で変更できるように追加したSNS・メール項目
    # 変数名を小文字の email_adress に統一しました
    x_url = models.URLField(max_length=200, blank=True, verbose_name="XのURL")
    instagram_url = models.URLField(max_length=200, blank=True, verbose_name="InstagramのURL")
    email_adress = models.EmailField(max_length=254, blank=True, verbose_name="メールアドレスのリンク")

    def __str__(self):
        return f'{self.user.username} Profile'


# --- Signals (ユーザー作成時にプロフィールを自動作成する設定) ---
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.get_or_create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()