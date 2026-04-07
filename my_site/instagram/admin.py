from .models import UserProfile, Follow, City, HashTag, Post, PostContent, PostLike, Review, ReviewLike, PostHashTag
from django.contrib import admin

class HahTageInline(admin.TabularInline):
    model = PostHashTag
    extra = 1

class PostAdmin(admin.ModelAdmin):
    inlines = [HahTageInline]

admin.site.register(UserProfile)
admin.site.register(Follow)
admin.site.register(City)
admin.site.register(HashTag)
admin.site.register(Post, PostAdmin)
admin.site.register(PostContent)
admin.site.register(PostLike)
admin.site.register(Review)
admin.site.register(ReviewLike)