# from django.contrib import admin
# from .models import (
#     User, Project, ProjectMember, Epic, Sprint, Task,
#     Tag, TaskTag, TestCase, AutomationScript, Attachment,
#     Comment, Notification, SubscriptionPlan, Subscription, Invoice
# )

# models = [User, Project, ProjectMember, Epic, Sprint, Task, Tag, TaskTag, 
#           TestCase, AutomationScript, Attachment, Comment, Notification,
#           SubscriptionPlan, Subscription, Invoice]

# for model in models:
#     admin.site.register(model)


from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import (
    User, Project, ProjectMember, Epic, Sprint, Task,
    Tag, TaskTag, TestCase, AutomationScript, Attachment,
    Comment, Notification, SubscriptionPlan, Subscription, Invoice
)

# This custom UserAdmin is necessary to prevent errors in the Django admin
# panel, which expects a 'username' field by default. We are reconfiguring it
# to work with your email-based custom User model.
class UserAdmin(BaseUserAdmin):
    # The fields to be used in displaying the User model.
    # These override the definitions on the base UserAdmin
    # that reference the absent username field.
    list_display = ('email', 'first_name', 'last_name', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('email',)
    
    # The fieldsets to display on the User change page.
    # We remove the 'username' field from here as well.
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'role')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

# Unregister the default User admin if it's registered
# (though it shouldn't be with a custom user model)
# admin.site.unregister(User)

# Register the custom User model with the custom UserAdmin
admin.site.register(User, UserAdmin)


# A list of all other models to be registered with the default admin interface.
other_models = [
    Project, ProjectMember, Epic, Sprint, Task, Tag, TaskTag, 
    TestCase, AutomationScript, Attachment, Comment, Notification,
    SubscriptionPlan, Subscription, Invoice
]

# Register all other models
for model in other_models:
    admin.site.register(model)
