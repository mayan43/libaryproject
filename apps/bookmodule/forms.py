from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price', 'edition', 'quantity', 'rating']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Book title'}),
            'author': forms.TextInput(attrs={'placeholder': 'Author name'}),
            'price': forms.NumberInput(attrs={'step': '0.01'}),
            'edition': forms.NumberInput(),
            'quantity': forms.NumberInput(),
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5}),
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Price cannot be negative.')
        return price

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity is not None and quantity < 0:
            raise forms.ValidationError('Quantity cannot be negative.')
        return quantity

    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        if rating is not None and not (1 <= rating <= 5):
            raise forms.ValidationError('Rating must be between 1 and 5.')
        return rating

from .models import Student, Address, Student2, Address2, BookCover


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'address']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Student name'}),
            'age': forms.NumberInput(attrs={'min': 1}),
            'address': forms.Select(),
        }


class Student2Form(forms.ModelForm):
    class Meta:
        model = Student2
        fields = ['name', 'age', 'addresses']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Student name'}),
            'age': forms.NumberInput(attrs={'min': 1}),
            'addresses': forms.CheckboxSelectMultiple(),
        }


class BookCoverForm(forms.ModelForm):
    class Meta:
        model = BookCover
        fields = ['title', 'cover_image']    