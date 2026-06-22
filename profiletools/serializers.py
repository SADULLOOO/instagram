from rest_framework import serializers
from .models import (
    Follower, Post, Reel, Story,
    Like, Comment, Repost, SavedPost, DeletedItem
)



class FollowerSerializer(serializers.ModelSerializer):
    follower_username = serializers.CharField(source='follower.username', read_only=True)
    following_username = serializers.CharField(source='following.username', read_only=True)

    class Meta:
        model = Follower
        fields = ['id', 'follower_username', 'following_username', 'created_at']
        read_only_fields = ['id', 'follower_username', 'created_at']


class PostSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    likes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    reposts_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            'id', 'username', 'image', 'description',
            'likes_count', 'comments_count', 'reposts_count',
            'created_at'
        ]
        read_only_fields = ['id', 'username', 'created_at']

    def get_likes_count(self, obj):
        return obj.likes.count()

    def get_comments_count(self, obj):
        return obj.comments.count()

    def get_reposts_count(self, obj):
        return obj.reposts.count()



class ReelSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    likes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    reposts_count = serializers.SerializerMethodField()

    class Meta:
        model = Reel
        fields = [
            'id', 'username', 'video', 'description',
            'likes_count', 'comments_count', 'reposts_count',
            'created_at'
        ]
        read_only_fields = ['id', 'username', 'created_at']

    def get_likes_count(self, obj):
        return obj.likes.count()

    def get_comments_count(self, obj):
        return obj.comments.count()

    def get_reposts_count(self, obj):
        return obj.reposts.count()



class StorySerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Story
        fields = ['id', 'username', 'image', 'created_at', 'expires_at']
        read_only_fields = ['id', 'username', 'created_at', 'expires_at']


class LikeSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Like
        fields = ['id', 'username', 'post', 'reel', 'created_at']
        read_only_fields = ['id', 'username', 'created_at']

    def validate(self, data):
        if not data.get('post') and not data.get('reel'):
            raise serializers.ValidationError("You must like either a post or a reel!")
        if data.get('post') and data.get('reel'):
            raise serializers.ValidationError("You can only like one at a time!")
        return data



class CommentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'username', 'post', 'reel', 'text', 'created_at']
        read_only_fields = ['id', 'username', 'created_at']

    def validate(self, data):
        if not data.get('post') and not data.get('reel'):
            raise serializers.ValidationError("You must comment on either a post or a reel!")
        if data.get('post') and data.get('reel'):
            raise serializers.ValidationError("You can only comment on one at a time!")
        return data


class RepostSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Repost
        fields = ['id', 'username', 'post', 'reel', 'created_at']
        read_only_fields = ['id', 'username', 'created_at']

    def validate(self, data):
        if not data.get('post') and not data.get('reel'):
            raise serializers.ValidationError("You must repost either a post or a reel!")
        if data.get('post') and data.get('reel'):
            raise serializers.ValidationError("You can only repost one at a time!")
        return data



class SavedPostSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = SavedPost
        fields = ['id', 'username', 'post', 'reel', 'created_at']
        read_only_fields = ['id', 'username', 'created_at']

    def validate(self, data):
        if not data.get('post') and not data.get('reel'):
            raise serializers.ValidationError("You must save either a post or a reel!")
        if data.get('post') and data.get('reel'):
            raise serializers.ValidationError("You can only save one at a time!")
        return data



class DeletedItemSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    is_restorable = serializers.BooleanField(read_only=True)

    class Meta:
        model = DeletedItem
        fields = [
            'id', 'username', 'post', 'reel', 'item_type',
            'deleted_at', 'restore_deadline', 'is_restorable'
        ]
        read_only_fields = [
            'id', 'username', 'deleted_at',
            'restore_deadline', 'is_restorable'
        ]