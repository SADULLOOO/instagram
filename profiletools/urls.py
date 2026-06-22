from django.urls import path
from .views import (
    FollowView, UnfollowView,
    MyFollowersListView, MyFollowingListView,

    PostListView, PostCreateView, PostDetailView,
    PostUpdateView, PostDeleteView, MyPostsListView,

    ReelListView, ReelCreateView, ReelDetailView,
    ReelUpdateView, ReelDeleteView, MyReelsListView,

    StoryListView, StoryCreateView, StoryDeleteView,

    LikeCreateView, LikeDeleteView,

    CommentCreateView, CommentListView, CommentDeleteView,

    RepostCreateView, RepostDeleteView,

    SavedPostCreateView, SavedPostListView, SavedPostDeleteView,

    TrashListView, TrashRestoreView, TrashPermanentDeleteView,
)

urlpatterns = [
    path('follow/<int:user_id>/', FollowView.as_view(), name='follow'),
    path('unfollow/<int:user_id>/', UnfollowView.as_view(), name='unfollow'),
    path('followers/', MyFollowersListView.as_view(), name='my-followers'),
    path('following/', MyFollowingListView.as_view(), name='my-following'),

    path('posts/', PostListView.as_view(), name='post-list'),
    path('posts/my/', MyPostsListView.as_view(), name='my-posts'),
    path('posts/create/', PostCreateView.as_view(), name='post-create'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('posts/<int:pk>/update/', PostUpdateView.as_view(), name='post-update'),
    path('posts/<int:pk>/delete/', PostDeleteView.as_view(), name='post-delete'),

    path('reels/', ReelListView.as_view(), name='reel-list'),
    path('reels/my/', MyReelsListView.as_view(), name='my-reels'),
    path('reels/create/', ReelCreateView.as_view(), name='reel-create'),
    path('reels/<int:pk>/', ReelDetailView.as_view(), name='reel-detail'),
    path('reels/<int:pk>/update/', ReelUpdateView.as_view(), name='reel-update'),
    path('reels/<int:pk>/delete/', ReelDeleteView.as_view(), name='reel-delete'),

    path('stories/', StoryListView.as_view(), name='story-list'),
    path('stories/create/', StoryCreateView.as_view(), name='story-create'),
    path('stories/<int:pk>/delete/', StoryDeleteView.as_view(), name='story-delete'),

    path('likes/', LikeCreateView.as_view(), name='like-create'),
    path('likes/<int:pk>/', LikeDeleteView.as_view(), name='like-delete'),

    path('comments/', CommentListView.as_view(), name='comment-list'),
    path('comments/create/', CommentCreateView.as_view(), name='comment-create'),
    path('comments/<int:pk>/', CommentDeleteView.as_view(), name='comment-delete'),

    path('reposts/', RepostCreateView.as_view(), name='repost-create'),
    path('reposts/<int:pk>/', RepostDeleteView.as_view(), name='repost-delete'),

    path('saved/', SavedPostListView.as_view(), name='saved-list'),
    path('saved/create/', SavedPostCreateView.as_view(), name='saved-create'),
    path('saved/<int:pk>/', SavedPostDeleteView.as_view(), name='saved-delete'),

    path('trash/', TrashListView.as_view(), name='trash-list'),
    path('trash/<int:pk>/restore/', TrashRestoreView.as_view(), name='trash-restore'),
    path('trash/<int:pk>/permanent/', TrashPermanentDeleteView.as_view(), name='trash-permanent-delete'),
]