from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Order',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('order_number', models.CharField(max_length=50, blank=False, null=False)),
                ('customer_name', models.CharField(max_length=150, blank=False, null=False)),
                ('total_price', models.DecimalField(max_digits=10, decimal_places=2, blank=False, null=False)),
                ('status', models.CharField(max_length=50, default='pending')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]
