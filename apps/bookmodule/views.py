from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Avg, Count, ExpressionWrapper, F, FloatField, Max, Min, Q, Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookCoverForm, BookForm, Student2Form, StudentForm
from .models import Address, Address2, Author, Book, BookCover, Publisher, Student, Student2


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))


def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, 'bookmodule/list_books.html')


def viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')


def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')


def links(request):
    return render(request, 'bookmodule/html5/links.html')


def formatting(request):
    return render(request, 'bookmodule/html5/text_formatting.html')


def listing(request):
    return render(request, 'bookmodule/html5/listing.html')


def tables(request):
    return render(request, 'bookmodule/html5/tables.html')


def __getBooksList():
    book1 = {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J.Humble and D. Farley'}
    book2 = {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    book3 = {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
    return [book1, book2, book3]


def searchBooks(request):
    if request.method == "POST":
        string = request.POST.get('keyword', '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower():
                contained = True
            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)
        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')


def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def complex_query(request):
    mybooks = (
        Book.objects.filter(author__isnull=False)
        .filter(title__icontains='and')
        .filter(edition__gte=2)
        .exclude(price__lte=100)[:10]
    )
    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    return render(request, 'bookmodule/index.html')


def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/lab8_task1.html', {'books': books})


def lab8_task2(request):
    books = Book.objects.filter(edition__gt=3).filter(
        Q(title__icontains='qu') | Q(author__icontains='qu')
    )
    return render(request, 'bookmodule/lab8_task2.html', {'books': books})


def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) & ~Q(title__icontains='qu') & ~Q(author__icontains='qu')
    )
    return render(request, 'bookmodule/lab8_task3.html', {'books': books})


def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/lab8_task4.html', {'books': books})


def lab8_task5(request):
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price'),
    )
    return render(request, 'bookmodule/lab8_task5.html', {'stats': stats})


def lab8_task7(request):
    students_per_city = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'bookmodule/lab8_task7.html', {'students_per_city': students_per_city})


# Task 1: حساب نسبة التوفر (Transient Field)
def lab9_task1(request):
    total_stock = Book.objects.aggregate(total=Sum('quantity'))['total'] or 1
    books = Book.objects.annotate(
        availability=ExpressionWrapper(
            (F('quantity') * 100.0) / total_stock,
            output_field=FloatField(),
        )
    )
    return render(request, 'bookmodule/lab9_task1.html', {'books': books, 'total_stock': total_stock})


# Task 2: عرض كل ناشر مع إجمالي كمية الكتب المتوفرة لديه
def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})


# Task 3: أقدم كتاب لكل ناشر
def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_book_date=Min('book__pubdate'))
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})


# Task 4: المتوسط، الأقل، والأعلى لسعر الكتب لكل ناشر
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price'),
    )
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})


# Task 5: عدد الكتب ذات التقييم العالي لكل ناشر
def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=Q(book__rating__gte=4)),
        total_quantity=Sum('book__quantity', filter=Q(book__rating__gte=4)),
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})


# Task 6: عدد الكتب لكل ناشر بشرط السعر والكمية
def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books_count=Count(
            'book',
            filter=Q(book__price__gt=50, book__quantity__gte=1, book__quantity__lt=5),
        )
    )
    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})


# Part 1 - Task 1: عرض الكتب مع روابط الإضافة والتعديل والحذف
def lab10_p1_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_p1_listbooks.html', {'books': books})


# Part 1 - Task 2: إضافة كتاب جديد
def lab10_p1_addbook(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        author = request.POST.get('author', '').strip() or 'Unknown'
        price = float(request.POST.get('price', 0.0) or 0.0)
        edition = int(request.POST.get('edition', 1) or 1)
        quantity = int(request.POST.get('quantity', 1) or 1)
        rating = int(request.POST.get('rating', 1) or 1)

        if title:
            Book.objects.create(
                title=title,
                author=author,
                price=price,
                edition=edition,
                quantity=quantity,
                rating=rating,
            )
            return redirect('lab10_p1_listbooks')

    return render(request, 'bookmodule/lab10_p1_addbook.html')


# Part 1 - Task 3: تعديل بيانات كتاب محدد حسب id
def lab10_p1_editbook(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.title = request.POST.get('title', book.title).strip()
        book.author = request.POST.get('author', book.author).strip() or 'Unknown'
        book.price = float(request.POST.get('price', book.price) or 0.0)
        book.edition = int(request.POST.get('edition', book.edition) or 1)
        book.quantity = int(request.POST.get('quantity', book.quantity) or 1)
        book.rating = int(request.POST.get('rating', book.rating) or 1)
        book.save()
        return redirect('lab10_p1_listbooks')

    return render(request, 'bookmodule/lab10_p1_editbook.html', {'book': book})


# Part 1 - Task 4: حذف كتاب محدد حسب id
def lab10_p1_deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('lab10_p1_listbooks')


# Part 2 - Task 1: عرض الكتب
def lab10_p2_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_p2_listbooks.html', {'books': books})


# Part 2 - Task 2: إضافة كتاب باستخدام BookForm
def lab10_p2_addbook(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lab10_p2_listbooks')
    else:
        form = BookForm()

    return render(request, 'bookmodule/lab10_p2_form.html', {
        'form': form,
        'page_title': 'Add Book (Part 2 - Django Form)',
    })


# Part 2 - Task 3: تعديل كتاب باستخدام BookForm
def lab10_p2_editbook(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('lab10_p2_listbooks')
    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/lab10_p2_form.html', {
        'form': form,
        'page_title': f'Edit Book: {book.title}',
    })


# Part 2 - Task 4: حذف كتاب
def lab10_p2_deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('lab10_p2_listbooks')


# ================= Lab 11 - Task 1: Student + Single Address (ForeignKey) =================
@login_required(login_url='/books/users/login')
def lab11_t1_list(request):
    students = Student.objects.select_related('address').all()
    return render(request, 'bookmodule/lab11_t1_list.html', {'students': students})


@login_required(login_url='/books/users/login')
def lab11_t1_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lab11_t1_list')
    else:
        form = StudentForm()
    return render(request, 'bookmodule/lab11_form.html', {
        'form': form,
        'page_title': 'Add Student (Single Address)',
        'cancel_url': 'lab11_t1_list',
    })


@login_required(login_url='/books/users/login')
def lab11_t1_edit(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('lab11_t1_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'bookmodule/lab11_form.html', {
        'form': form,
        'page_title': f'Edit Student: {student.name}',
        'cancel_url': 'lab11_t1_list',
    })


@login_required(login_url='/books/users/login')
def lab11_t1_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('lab11_t1_list')


# ================= Lab 11 - Task 2: Student2 + Multiple Addresses (ManyToMany) =================
@login_required(login_url='/books/users/login')
def lab11_t2_list(request):
    students = Student2.objects.prefetch_related('addresses').all()
    return render(request, 'bookmodule/lab11_t2_list.html', {'students': students})


@login_required(login_url='/books/users/login')
def lab11_t2_add(request):
    if request.method == 'POST':
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lab11_t2_list')
    else:
        form = Student2Form()
    return render(request, 'bookmodule/lab11_form.html', {
        'form': form,
        'page_title': 'Add Student (Multiple Addresses)',
        'cancel_url': 'lab11_t2_list',
    })


@login_required(login_url='/books/users/login')
def lab11_t2_edit(request, id):
    student = get_object_or_404(Student2, id=id)
    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('lab11_t2_list')
    else:
        form = Student2Form(instance=student)
    return render(request, 'bookmodule/lab11_form.html', {
        'form': form,
        'page_title': f'Edit Student: {student.name}',
        'cancel_url': 'lab11_t2_list',
    })


@login_required(login_url='/books/users/login')
def lab11_t2_delete(request, id):
    student = get_object_or_404(Student2, id=id)
    student.delete()
    return redirect('lab11_t2_list')


# ================= Lab 11 - Task 3: Model & Form with Image Upload =================
@login_required(login_url='/books/users/login')
def lab11_t3_covers(request):
    if request.method == 'POST':
        form = BookCoverForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lab11_t3_covers')
    else:
        form = BookCoverForm()

    covers = BookCover.objects.order_by('-uploaded_at')
    return render(request, 'bookmodule/lab11_t3_covers.html', {
        'form': form,
        'covers': covers,
    })


# ================= Lab 12: Auth, Sessions & Messages =================
def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'You have successfully registered. Please log in.')
            return redirect('login_user')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = UserCreationForm()

    return render(request, 'bookmodule/register.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'Login successfully.')
            next_url = request.GET.get('next') or request.POST.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('lab11_t1_list')
        messages.error(request, 'Invalid username or password.')

    return render(request, 'bookmodule/login.html')


def logout_user(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login_user')