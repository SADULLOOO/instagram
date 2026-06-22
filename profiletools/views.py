from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import (
    Follower, Post, Reel, Story,
    Like, Comment, Repost, SavedPost, DeletedItem
)
from .serializers import (
    FollowerSerializer, PostSerializer, ReelSerializer,
    StorySerializer, LikeSerializer, CommentSerializer,
    RepostSerializer, SavedPostSerializer, DeletedItemSerializer
)
from .permissions import IsOwner, IsOwnerOrReadOnly
from myprofile.models import Profile
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator

class FollowView(APIView):
    """
    POST /api/follow/<user_id>/
    Follow a user
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, user_id):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user_to_follow = get_object_or_404(User, id=user_id)

        if user_to_follow == request.user:
            return Response(
                {"error": "You cannot follow yourself!"},
                status=status.HTTP_400_BAD_REQUEST
            )

        follow, created = Follower.objects.get_or_create(
            follower=request.user,
            following=user_to_follow
        )

        if not created:
            return Response(
                {"error": "You already follow this user!"},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {"message": f"You are now following {user_to_follow.username}!"},
            status=status.HTTP_201_CREATED
        )


class UnfollowView(APIView):
    """
    DELETE /api/unfollow/<user_id>/
    Unfollow a user
    """
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, user_id):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user_to_unfollow = get_object_or_404(User, id=user_id)

        follow = Follower.objects.filter(
            follower=request.user,
            following=user_to_unfollow
        ).first()

        if not follow:
            return Response(
                {"error": "You are not following this user!"},
                status=status.HTTP_400_BAD_REQUEST
            )

        follow.delete()
        return Response(
            {"message": f"You unfollowed {user_to_unfollow.username}!"},
            status=status.HTTP_200_OK
        )


class MyFollowersListView(generics.ListAPIView):
    """
    GET /api/followers/
    Get list of your followers
    """
    serializer_class = FollowerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Follower.objects.filter(following=self.request.user)


class MyFollowingListView(generics.ListAPIView):
    """
    GET /api/following/
    Get list of people you follow
    """
    serializer_class = FollowerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Follower.objects.filter(follower=self.request.user)



class PostListView(generics.ListAPIView):
    @method_decorator(cache_page(60 * 15))
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
    """
    GET /api/posts/
    List all posts (feed)
    """
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Post.objects.filter(is_deleted=False).order_by('-created_at')


class PostCreateView(generics.CreateAPIView):
    """
    POST /api/posts/create/
    Create a new post
    """
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        profile = get_object_or_404(Profile, user=self.request.user)
        serializer.save(user=self.request.user, profile=profile)


class PostDetailView(generics.RetrieveAPIView):
    @method_decorator(cache_page(60 * 15))
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
    """
    GET /api/posts/<id>/
    Get a single post
    """
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Post.objects.filter(is_deleted=False)


class PostUpdateView(generics.UpdateAPIView):
    """
    PUT/PATCH /api/posts/<id>/update/
    Update your post
    """
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Post.objects.filter(is_deleted=False)


class PostDeleteView(APIView):
    """
    DELETE /api/posts/<id>/delete/
    Soft delete — moves post to trash basket
    """
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def delete(self, request, pk):
        post = get_object_or_404(Post, pk=pk, is_deleted=False)
        self.check_object_permissions(request, post)

        post.is_deleted = True
        post.save()

        DeletedItem.objects.create(
            user=request.user,
            post=post,
            item_type='post'
        )

        return Response(
            {"message": "Post moved to trash! You have 30 days to restore it."},
            status=status.HTTP_200_OK
        )


class MyPostsListView(generics.ListAPIView):
    """
    GET /api/posts/my/
    Get all your own posts
    """
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Post.objects.filter(
            user=self.request.user,
            is_deleted=False
        ).order_by('-created_at')



class ReelListView(generics.ListAPIView):
    @method_decorator(cache_page(60 * 15))
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
    """
    GET /api/reels/
    List all reels
    """
    serializer_class = ReelSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Reel.objects.filter(is_deleted=False).order_by('-created_at')


class ReelCreateView(generics.CreateAPIView):
    """
    POST /api/reels/create/
    Create a new reel
    """
    serializer_class = ReelSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        profile = get_object_or_404(Profile, user=self.request.user)
        serializer.save(user=self.request.user, profile=profile)


class ReelDetailView(generics.RetrieveAPIView):
    @method_decorator(cache_page(60 * 15))
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
    """
    GET /api/reels/<id>/
    Get a single reel
    """
    serializer_class = ReelSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Reel.objects.filter(is_deleted=False)


class ReelUpdateView(generics.UpdateAPIView):
    """
    PUT/PATCH /api/reels/<id>/update/
    Update your reel
    """
    serializer_class = ReelSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Reel.objects.filter(is_deleted=False)


class ReelDeleteView(APIView):
    """
    DELETE /api/reels/<id>/delete/
    Soft delete — moves reel to trash basket
    """
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def delete(self, request, pk):
        reel = get_object_or_404(Reel, pk=pk, is_deleted=False)
        self.check_object_permissions(request, reel)

        reel.is_deleted = True
        reel.save()

        DeletedItem.objects.create(
            user=request.user,
            reel=reel,
            item_type='reel'
        )

        return Response(
            {"message": "Reel moved to trash! You have 30 days to restore it."},
            status=status.HTTP_200_OK
        )


class MyReelsListView(generics.ListAPIView):
    """
    GET /api/reels/my/
    Get all your own reels
    """
    serializer_class = ReelSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Reel.objects.filter(
            user=self.request.user,
            is_deleted=False
        ).order_by('-created_at')



class StoryListView(generics.ListAPIView):
    """
    GET /api/stories/
    List all active (not expired) stories
    """
    serializer_class = StorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Story.objects.filter(
            expires_at__gt=timezone.now()
        ).order_by('-created_at')


class StoryCreateView(generics.CreateAPIView):
    """
    POST /api/stories/create/
    Create a new story
    """
    serializer_class = StorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        profile = get_object_or_404(Profile, user=self.request.user)
        serializer.save(user=self.request.user, profile=profile)


class StoryDeleteView(generics.DestroyAPIView):
    """
    DELETE /api/stories/<id>/delete/
    Delete your story
    """
    serializer_class = StorySerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Story.objects.filter(user=self.request.user)



class LikeCreateView(generics.CreateAPIView):
    """
    POST /api/likes/
    Like a post or reel
    """
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class LikeDeleteView(generics.DestroyAPIView):
    """
    DELETE /api/likes/<id>/
    Unlike a post or reel
    """
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Like.objects.filter(user=self.request.user)


class CommentCreateView(generics.CreateAPIView):
    """
    POST /api/comments/
    Comment on a post or reel
    """
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CommentListView(generics.ListAPIView):
    """
    GET /api/comments/?post=<id> or ?reel=<id>
    List comments for a post or reel
    """
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        post_id = self.request.query_params.get('post')
        reel_id = self.request.query_params.get('reel')

        if post_id:
            return Comment.objects.filter(post_id=post_id).order_by('-created_at')
        if reel_id:
            return Comment.objects.filter(reel_id=reel_id).order_by('-created_at')
        return Comment.objects.none()


class CommentDeleteView(generics.DestroyAPIView):
    """
    DELETE /api/comments/<id>/
    Delete your own comment
    """
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Comment.objects.filter(user=self.request.user)



class RepostCreateView(generics.CreateAPIView):
    """
    POST /api/reposts/
    Repost a post or reel
    """
    serializer_class = RepostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class RepostDeleteView(generics.DestroyAPIView):
    """
    DELETE /api/reposts/<id>/
    Remove your repost
    """
    serializer_class = RepostSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Repost.objects.filter(user=self.request.user)



class SavedPostCreateView(generics.CreateAPIView):
    """
    POST /api/saved/
    Save a post or reel
    """
    serializer_class = SavedPostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        profile = get_object_or_404(Profile, user=self.request.user)
        serializer.save(user=self.request.user, profile=profile)


class SavedPostListView(generics.ListAPIView):
    """
    GET /api/saved/
    Get all your saved posts and reels
    """
    serializer_class = SavedPostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SavedPost.objects.filter(
            user=self.request.user
        ).order_by('-created_at')


class SavedPostDeleteView(generics.DestroyAPIView):
    """
    DELETE /api/saved/<id>/
    Unsave a post or reel
    """
    serializer_class = SavedPostSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return SavedPost.objects.filter(user=self.request.user)



class TrashListView(generics.ListAPIView):
    """
    GET /api/trash/
    Get all your deleted items (within 30 days)
    """
    serializer_class = DeletedItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return DeletedItem.objects.filter(
            user=self.request.user,
            restore_deadline__gt=timezone.now()
        ).order_by('-deleted_at')


class TrashRestoreView(APIView):
    """
    POST /api/trash/<id>/restore/
    Restore a deleted post or reel
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        deleted_item = get_object_or_404(
            DeletedItem, pk=pk, user=request.user
        )

        if not deleted_item.is_restorable:
            return Response(
                {"error": "This item has passed the 30-day restore deadline!"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if deleted_item.post:
            deleted_item.post.is_deleted = False
            deleted_item.post.save()

        if deleted_item.reel:
            deleted_item.reel.is_deleted = False
            deleted_item.reel.save()

        deleted_item.delete()

        return Response(
            {"message": "Item restored successfully!"},
            status=status.HTTP_200_OK
        )


class TrashPermanentDeleteView(APIView):
    """
    DELETE /api/trash/<id>/permanent/
    Permanently delete an item from trash
    """
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, pk):
        deleted_item = get_object_or_404(
            DeletedItem, pk=pk, user=request.user
        )

        if deleted_item.post:
            deleted_item.post.delete()
        if deleted_item.reel:
            deleted_item.reel.delete()

        deleted_item.delete()

        return Response(
            {"message": "Item permanently deleted!"},
            status=status.HTTP_200_OK
        )