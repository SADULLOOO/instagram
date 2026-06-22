from django.db import models
from django.contrib.auth import get_user_model 
from django.utils import timezone
from datetime import timedelta
from myprofile.models import Profile
User = get_user_model()  

class Follower(models.Model):
    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    following = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('follower', 'following') 

    def __str__(self):
        return f"{self.follower.username} → {self.following.username}"


class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='posts')
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_deleted = models.BooleanField(default=False) 

    def __str__(self):
        return f"Post by {self.user.username} at {self.created_at}"


class Reel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reels')
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='reels')
    video = models.FileField(upload_to='reels/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_deleted = models.BooleanField(default=False)  

    def __str__(self):
        return f"Reel by {self.user.username} at {self.created_at}"


class Story(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='stories')
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='stories')
    image = models.ImageField(upload_to='stories/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(blank=True, null=True) 

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(hours=24)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Story by {self.user.username}"


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes', blank=True, null=True)
    reel = models.ForeignKey(Reel, on_delete=models.CASCADE, related_name='likes', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('user', 'post'), ('user', 'reel')] 

    def __str__(self):
        target = f"post {self.post_id}" if self.post else f"reel {self.reel_id}"
        return f"{self.user.username} liked {target}"


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', blank=True, null=True)
    reel = models.ForeignKey(Reel, on_delete=models.CASCADE, related_name='comments', blank=True, null=True)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        target = f"post {self.post_id}" if self.post else f"reel {self.reel_id}"
        return f"{self.user.username} commented on {target}"


class Repost(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reposts')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='reposts', blank=True, null=True)
    reel = models.ForeignKey(Reel, on_delete=models.CASCADE, related_name='reposts', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('user', 'post'), ('user', 'reel')]  

    def __str__(self):
        target = f"post {self.post_id}" if self.post else f"reel {self.reel_id}"
        return f"{self.user.username} reposted {target}"


class SavedPost(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_posts')
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='saved_posts')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='saved_by', blank=True, null=True)
    reel = models.ForeignKey(Reel, on_delete=models.CASCADE, related_name='saved_by', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('user', 'post'), ('user', 'reel')] 

    def __str__(self):
        target = f"post {self.post_id}" if self.post else f"reel {self.reel_id}"
        return f"{self.user.username} saved {target}"


class DeletedItem(models.Model):
    """Trash basket - items are permanently deleted after 30 days"""

    ITEM_TYPE_CHOICES = [
        ('post', 'Post'),
        ('reel', 'Reel'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='deleted_items')
    post = models.ForeignKey(Post, on_delete=models.SET_NULL, null=True, blank=True, related_name='deleted_record')
    reel = models.ForeignKey(Reel, on_delete=models.SET_NULL, null=True, blank=True, related_name='deleted_record')
    item_type = models.CharField(max_length=10, choices=ITEM_TYPE_CHOICES)
    deleted_at = models.DateTimeField(auto_now_add=True)
    restore_deadline = models.DateTimeField() 

    def save(self, *args, **kwargs):
        if not self.restore_deadline:
            self.restore_deadline = timezone.now() + timedelta(days=30)
        super().save(*args, **kwargs)

    @property
    def is_restorable(self):
        return timezone.now() < self.restore_deadline

    def __str__(self):
        return f"{self.user.username} deleted {self.item_type} at {self.deleted_at}"
# Create your models here.
