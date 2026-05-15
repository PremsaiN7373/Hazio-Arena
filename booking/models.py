from django.db import models

SPORT_CHOICES = [
    ('Cricket', 'Cricket'),
    ('Football', 'Football'),
    ('Swimming', 'Swimming'),
    ('Badminton', 'Badminton'),
    ('Tennis', 'Tennis'),
]

class Booking(models.Model):

    sport = models.CharField(max_length=20, choices=SPORT_CHOICES)

    name = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    email = models.EmailField()

    members = models.IntegerField()

    booking_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    hours = models.IntegerField()

    def __str__(self):
        return self.name