import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from user.models import User
from courses.models import Category, Course, Lesson, Review
from decimal import Decimal

# Clear existing data (optional)
print("Clearing existing data...")
Lesson.objects.all().delete()
Review.objects.all().delete()
Course.objects.all().delete()
Category.objects.all().delete()

# Create categories
print("Creating categories...")
categories_data = [
    {'title': 'Web Development', 'slug': 'web-development'},
    {'title': 'Data Science', 'slug': 'data-science'},
    {'title': 'Mobile Development', 'slug': 'mobile-development'},
    {'title': 'Programming Languages', 'slug': 'programming-languages'},
    {'title': 'Database', 'slug': 'database'},
    {'title': 'DevOps', 'slug': 'devops'},
]

categories = {}
for cat_data in categories_data:
    category = Category.objects.create(**cat_data)
    categories[cat_data['slug']] = category
    print(f"Created category: {category.title}")

# Get superuser
superuser = User.objects.filter(is_superuser=True).first()

# Create courses
print("\nCreating courses...")
courses_data = [
    {
        'title': 'Complete Python Bootcamp',
        'category': categories['programming-languages'],
        'created_by': 'John Doe',
        'slug': 'complete-python-bootcamp',
        'short_description': 'Learn Python from scratch with hands-on projects and real-world examples.',
        'description': 'This comprehensive Python course covers everything from basics to advanced topics including OOP, file handling, web scraping, and more. Perfect for beginners and intermediate learners.',
        'outcome': 'Build real Python applications, Understand OOP concepts, Work with APIs',
        'requirements': 'Basic computer knowledge, No prior programming experience needed',
        'language': 'English',
        'price': 49.99,
        'level': 'Beginner',
        'rating': Decimal('4.5'),
        'user': superuser,
        'is_published': True,
    },
    {
        'title': 'React - The Complete Guide',
        'category': categories['web-development'],
        'created_by': 'Jane Smith',
        'slug': 'react-complete-guide',
        'short_description': 'Master React.js with hooks, context, Redux, and Next.js in this comprehensive course.',
        'description': 'Learn React from the ground up! This course covers React basics, hooks, state management with Redux, routing, and even Next.js for server-side rendering.',
        'outcome': 'Build modern React applications, Master React Hooks, Implement Redux',
        'requirements': 'HTML, CSS, and JavaScript basics',
        'language': 'English',
        'price': 59.99,
        'level': 'Intermediate',
        'rating': Decimal('4.7'),
        'user': superuser,
        'is_published': True,
    },
    {
        'title': 'Data Science with Python',
        'category': categories['data-science'],
        'created_by': 'Dr. Sarah Johnson',
        'slug': 'data-science-python',
        'short_description': 'Master data analysis, visualization, and machine learning with Python.',
        'description': 'Comprehensive data science course covering NumPy, Pandas, Matplotlib, Seaborn, and Scikit-learn. Learn to analyze data and build ML models.',
        'outcome': 'Analyze complex datasets, Create visualizations, Build ML models',
        'requirements': 'Basic Python knowledge',
        'language': 'English',
        'price': 79.99,
        'level': 'Intermediate',
        'rating': Decimal('4.8'),
        'user': superuser,
        'is_published': True,
    },
    {
        'title': 'Node.js Backend Development',
        'category': categories['web-development'],
        'created_by': 'Mike Wilson',
        'slug': 'nodejs-backend-development',
        'short_description': 'Build scalable backend applications with Node.js, Express, and MongoDB.',
        'description': 'Learn to create RESTful APIs, handle authentication, work with databases, and deploy Node.js applications to production.',
        'outcome': 'Build REST APIs, Implement authentication, Work with MongoDB',
        'requirements': 'JavaScript fundamentals',
        'language': 'English',
        'price': 54.99,
        'level': 'Intermediate',
        'rating': Decimal('4.6'),
        'user': superuser,
        'is_published': True,
    },
    {
        'title': 'Flutter Mobile Development',
        'category': categories['mobile-development'],
        'created_by': 'Emily Chen',
        'slug': 'flutter-mobile-development',
        'short_description': 'Create beautiful cross-platform mobile apps with Flutter and Dart.',
        'description': 'Master Flutter framework to build iOS and Android apps from a single codebase. Learn widgets, state management, and app deployment.',
        'outcome': 'Build cross-platform apps, Master Flutter widgets, Publish to app stores',
        'requirements': 'Basic programming knowledge',
        'language': 'English',
        'price': 64.99,
        'level': 'Beginner',
        'rating': Decimal('4.4'),
        'user': superuser,
        'is_published': True,
    },
    {
        'title': 'SQL and Database Design',
        'category': categories['database'],
        'created_by': 'Robert Brown',
        'slug': 'sql-database-design',
        'short_description': 'Master SQL queries, database design, and optimization techniques.',
        'description': 'Learn SQL from basics to advanced queries, database normalization, indexing, and performance optimization with PostgreSQL and MySQL.',
        'outcome': 'Write complex SQL queries, Design efficient databases, Optimize performance',
        'requirements': 'No prior experience needed',
        'language': 'English',
        'price': 44.99,
        'level': 'Beginner',
        'rating': Decimal('4.5'),
        'user': superuser,
        'is_published': True,
    },
    {
        'title': 'Docker and Kubernetes',
        'category': categories['devops'],
        'created_by': 'Alex Martinez',
        'slug': 'docker-kubernetes',
        'short_description': 'Learn containerization with Docker and orchestration with Kubernetes.',
        'description': 'Master Docker containers, Docker Compose, and Kubernetes for deploying and managing containerized applications at scale.',
        'outcome': 'Containerize applications, Deploy with Kubernetes, Manage clusters',
        'requirements': 'Basic Linux and networking knowledge',
        'language': 'English',
        'price': 69.99,
        'level': 'Advanced',
        'rating': Decimal('4.7'),
        'user': superuser,
        'is_published': True,
    },
    {
        'title': 'JavaScript ES6+ Masterclass',
        'category': categories['programming-languages'],
        'created_by': 'Lisa Anderson',
        'slug': 'javascript-es6-masterclass',
        'short_description': 'Deep dive into modern JavaScript with ES6+ features and best practices.',
        'description': 'Master modern JavaScript including arrow functions, promises, async/await, modules, classes, and more. Build real projects.',
        'outcome': 'Write modern JavaScript, Understand async programming, Use ES6+ features',
        'requirements': 'Basic JavaScript knowledge',
        'language': 'English',
        'price': 39.99,
        'level': 'Intermediate',
        'rating': Decimal('4.6'),
        'user': superuser,
        'is_published': True,
    },
]

courses = []
for course_data in courses_data:
    course = Course.objects.create(**course_data)
    courses.append(course)
    print(f"Created course: {course.title}")

# Create lessons for each course
print("\nCreating lessons...")
lessons_data = [
    # Python Bootcamp lessons
    {'course': courses[0], 'title': 'Introduction to Python', 'duration': 1.5},
    {'course': courses[0], 'title': 'Variables and Data Types', 'duration': 2.0},
    {'course': courses[0], 'title': 'Control Flow and Loops', 'duration': 2.5},
    {'course': courses[0], 'title': 'Functions and Modules', 'duration': 3.0},
    {'course': courses[0], 'title': 'Object-Oriented Programming', 'duration': 3.5},
    
    # React lessons
    {'course': courses[1], 'title': 'React Fundamentals', 'duration': 2.0},
    {'course': courses[1], 'title': 'Components and Props', 'duration': 2.5},
    {'course': courses[1], 'title': 'State and Lifecycle', 'duration': 3.0},
    {'course': courses[1], 'title': 'React Hooks Deep Dive', 'duration': 3.5},
    {'course': courses[1], 'title': 'Redux State Management', 'duration': 4.0},
    
    # Data Science lessons
    {'course': courses[2], 'title': 'NumPy Basics', 'duration': 2.0},
    {'course': courses[2], 'title': 'Pandas for Data Analysis', 'duration': 3.0},
    {'course': courses[2], 'title': 'Data Visualization', 'duration': 2.5},
    {'course': courses[2], 'title': 'Machine Learning Intro', 'duration': 3.5},
    
    # Node.js lessons
    {'course': courses[3], 'title': 'Node.js Basics', 'duration': 1.5},
    {'course': courses[3], 'title': 'Express Framework', 'duration': 2.5},
    {'course': courses[3], 'title': 'MongoDB Integration', 'duration': 3.0},
    {'course': courses[3], 'title': 'Authentication & Security', 'duration': 3.5},
    
    # Flutter lessons
    {'course': courses[4], 'title': 'Flutter Setup and Basics', 'duration': 2.0},
    {'course': courses[4], 'title': 'Widgets and Layouts', 'duration': 2.5},
    {'course': courses[4], 'title': 'State Management', 'duration': 3.0},
    {'course': courses[4], 'title': 'API Integration', 'duration': 2.5},
]

for lesson_data in lessons_data:
    lesson = Lesson.objects.create(**lesson_data)
    print(f"Created lesson: {lesson.title} for {lesson.course.title}")

# Create some additional users for reviews
print("\nCreating additional users...")
users_data = [
    {'email': 'alice@example.com', 'name': 'Alice Johnson', 'password': 'password123'},
    {'email': 'bob@example.com', 'name': 'Bob Smith', 'password': 'password123'},
    {'email': 'charlie@example.com', 'name': 'Charlie Brown', 'password': 'password123'},
]

review_users = []
for user_data in users_data:
    user, created = User.objects.get_or_create(
        email=user_data['email'],
        defaults={'name': user_data['name']}
    )
    if created:
        user.set_password(user_data['password'])
        user.save()
        print(f"Created user: {user.name}")
    review_users.append(user)

# Create reviews
print("\nCreating reviews...")
reviews_data = [
    {'course': courses[0], 'user': review_users[0], 'rating': Decimal('5.0'), 'comment': 'Excellent course! Very comprehensive and easy to follow.'},
    {'course': courses[0], 'user': review_users[1], 'rating': Decimal('4.0'), 'comment': 'Great content, learned a lot about Python.'},
    {'course': courses[1], 'user': review_users[0], 'rating': Decimal('5.0'), 'comment': 'Best React course I have taken. Highly recommended!'},
    {'course': courses[1], 'user': review_users[2], 'rating': Decimal('4.5'), 'comment': 'Very detailed and practical examples.'},
    {'course': courses[2], 'user': review_users[1], 'rating': Decimal('5.0'), 'comment': 'Perfect for data science beginners!'},
    {'course': courses[3], 'user': review_users[2], 'rating': Decimal('4.5'), 'comment': 'Good coverage of Node.js backend development.'},
    {'course': courses[4], 'user': review_users[0], 'rating': Decimal('4.0'), 'comment': 'Nice introduction to Flutter development.'},
]

for review_data in reviews_data:
    review = Review.objects.create(**review_data)
    print(f"Created review for {review.course.title} by {review.user.name}")

print("\n✅ Database populated successfully!")
print(f"Created {Category.objects.count()} categories")
print(f"Created {Course.objects.count()} courses")
print(f"Created {Lesson.objects.count()} lessons")
print(f"Created {Review.objects.count()} reviews")
print(f"Total users: {User.objects.count()}")
