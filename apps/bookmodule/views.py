from django.shortcuts import render
from django.http import HttpResponse 
from .models import Book
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min
from .models import Book, Address, Student
from django.db.models import Count
from django.db.models import Sum, Avg, Min, Max, Count, Q, F, FloatField, ExpressionWrapper
from .models import Book, Publisher, Author

from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm

from .models import Student, Address, Student2, Address2, BookCover
from .forms import StudentForm, Student2Form, BookCoverForm



""" def index(request): 
    name = request.GET.get("name") or "world!" 
    return render(request, "bookmodule/index.html" , {"name": name}) """

def index2(request, val1 = 0):   
    return HttpResponse("value1 = "+str(val1)) 

""" def viewbook(request, bookId): 
# assume that we have the following books somewhere (e.g. database) 
  book1 = {'id':123, 'title':'Continuous Delivery', 'author':'J. Humble and D. Farley'} 
  book2 = {'id':456, 'title':'Secrets of Reverse Engineering', 'author':'E. Eilam'} 
  
  targetBook = None 
  if book1['id'] == bookId: 
     targetBook = book1 
  if book2['id'] == bookId: 
     targetBook = book2 

  context = {'book':targetBook} # book is the variable name accessible by the template 
  return render(request, 'bookmodule/show.html', context) """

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
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    return [book1, book2, book3]

def searchBooks(request):
    if request.method == "POST":
        string = request.POST.get('keyword', '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        
        books = [
            {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J.Humble and D. Farley'},
            {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'},
            {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
        ]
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

def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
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
    mybooks = Book.objects.filter(title__icontains='and') # استعلام يبحث عن الكتب التي تحتوي على كلمة and في العنوان
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def complex_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=2).exclude(price__lte=100)[:10]
    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')


   

def lab8_task1(request):
    # استعلام الكتب التي سعرها أقل من أو يساوي 80 باستخدام Q
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/lab8_task1.html', {'books': books})


def lab8_task2(request):
    books = Book.objects.filter(edition__gt=3).filter(Q(title__icontains='qu') | Q(author__icontains='qu'))
    return render(request, 'bookmodule/lab8_task2.html', {'books': books})

def lab8_task3(request):
    books = Book.objects.filter(~Q(edition__gt=3) & ~Q(title__icontains='qu') & ~Q(author__icontains='qu'))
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
        min_price=Min('price')
    )
    return render(request, 'bookmodule/lab8_task5.html', {'stats': stats})

from django.db.models import Count

def lab8_task7(request):
    students_per_city = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'bookmodule/lab8_task7.html', {'students_per_city': students_per_city})



# Task 1: حساب نسبة التوفر (Transient Field)
def lab9_task1(request):
    total_stock = Book.objects.aggregate(total=Sum('quantity'))['total'] or 1
    books = Book.objects.annotate(
        availability=ExpressionWrapper(
            (F('quantity') * 100.0) / total_stock,
            output_field=FloatField()
        )
    )
    return render(request, 'bookmodule/lab9_task1.html', {'books': books, 'total_stock': total_stock})

# Task 2: عرض كل ناشر مع إجمالي كمية الكتب المتوفرة لديه
def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})

# Task 3: أقدم كتاب لكل ناشر (أقل تاريخ نشر Min pubdate)
def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_book_date=Min('book__pubdate'))
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})

# Task 4: المتوسط، الأقل، والأعلى لسعر الكتب لكل ناشر
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})

# Task 5: عدد الكتب ذات التقييم العالي (مثلاً rating >= 4) لكل ناشر
def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=Q(book__rating__gte=4)),
        total_quantity=Sum('book__quantity', filter=Q(book__rating__gte=4))
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})

# Task 6: عدد الكتب لكل ناشر بشرط: السعر > 50 والكمية >= 1 و < 5
def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books_count=Count(
            'book',
            filter=Q(book__price__gt=50, book__quantity__gte=1, book__quantity__lt=5)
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



# ================= Task 1: Student + Single Address (ForeignKey) =================
def lab11_t1_list(request):
    students = Student.objects.select_related('address').all()
    return render(request, 'bookmodule/lab11_t1_list.html', {'students': students})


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


def lab11_t1_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('lab11_t1_list')


# ================= Task 2: Student2 + Multiple Addresses (ManyToMany) =================
def lab11_t2_list(request):
    students = Student2.objects.prefetch_related('addresses').all()
    return render(request, 'bookmodule/lab11_t2_list.html', {'students': students})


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


def lab11_t2_delete(request, id):
    student = get_object_or_404(Student2, id=id)
    student.delete()
    return redirect('lab11_t2_list')


# ================= Task 3: Model & Form with Image Upload =================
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