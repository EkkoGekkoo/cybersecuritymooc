from django.db import migrations
from django.contrib.auth.hashers import make_password
from pages.models import Task

def seed_data(apps, schema_editor):
    User = apps.get_model("auth", "User")
    Task = apps.get_model("pages", "Task")
    
    alice = User.objects.create(
        username="alice",
        password=make_password("redqueen")
    )

    bob = User.objects.create(
        username="bob",
        password=make_password("squarepants")
    )

    Task.objects.create(user=alice, content="Do the dishes")
    Task.objects.create(user=alice, content="Walk that dawg")
    Task.objects.create(user=alice, content="Wipe the floor")
    Task.objects.create(user=alice, content="Steal cookies")

    Task.objects.create(user=bob, content="Commit CSFR")
    Task.objects.create(user=bob, content="REDACTED")
    Task.objects.create(user=bob, content="Sleep")
    Task.objects.create(user=bob, content="Hide the body")
    Task.objects.create(user=bob, content="Call gran")


class Migration(migrations.Migration):

    dependencies = [
        ("pages", "0002_alter_task_user"),
    ]

    operations = [
        migrations.RunPython(seed_data),
    ]