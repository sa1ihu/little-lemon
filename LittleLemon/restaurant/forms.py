from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['first_name', 'reservation_date', 'reservation_time']
        widgets = {
            'reservation_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'reservation_time': forms.Select(choices=[
                ('17:00', '5:00 PM'),
                ('18:00', '6:00 PM'),
                ('19:00', '7:00 PM'),
                ('20:00', '8:00 PM'),
                ('21:00', '9:00 PM'),
                ('22:00', '10:00 PM'),
            ], attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'})
        }