import json
from pathlib import Path
from django.conf import settings
from django.core.mail import send_mail
from django.http import FileResponse, Http404, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .models import ContactMessage


def home(request):
    context = {
        'profile': {
            'name': 'THIRUMAL P',
            'role': 'Python Full Stack Developer',
            'email': 'thiru43006@gmail.com',
            'phone': '6369006764',
            'location': 'Chennai, India',
            'linkedin': 'https://linkedin.com/in/thirumal-p-5234a9266',
            'github': 'https://github.com/thirumal092003',
            'old_portfolio': 'https://thirumal092003.github.io/My-Portfolio',
            'summary': (
                'Python Full Stack Developer with 1+ years of hands-on experience, primarily '
                'focused on front-end development and building responsive web applications using '
                'HTML, CSS, JavaScript, and React.js. Proficient in back-end development with '
                'Python, Django, MySQL, and Git. Currently expanding knowledge in networking '
                'fundamentals — including routing, VLAN, OSI model, and subnetting — to strengthen '
                'project infrastructure understanding. Uses AI tools for efficient debugging and '
                'problem-solving, with a strong passion for continuous learning in modern web technologies.'
            ),
        },
        'stats': [
            {'value': '500+', 'label': 'Students Trained'},
            {'value': '50+', 'label': 'Bootcamp Learners'},
            {'value': '4+', 'label': 'Live Projects'},
            {'value': '8.6', 'label': 'B.Tech CGPA'},
        ],
        'skills': [
            {
                'category': 'Frontend',
                'icon': 'fa-code',
                'items': ['HTML5', 'CSS3', 'Bootstrap', 'JavaScript (ES6)', 'React.js'],
                'level': 92,
            },
            {
                'category': 'Backend',
                'icon': 'fa-server',
                'items': ['Python', 'Django'],
                'level': 88,
            },
            {
                'category': 'Database',
                'icon': 'fa-database',
                'items': ['MySQL', 'SQLite'],
                'level': 84,
            },
            {
                'category': 'Version Control & Deploy',
                'icon': 'fa-code-branch',
                'items': ['Git', 'GitHub', 'Vercel'],
                'level': 86,
            },
            {
                'category': 'Networking',
                'icon': 'fa-network-wired',
                'items': ['Routing', 'VLAN', 'OSI Model', 'Subnetting'],
                'level': 72,
            },
        ],
        'experience': [
            {
                'role': 'Technical Trainer',
                'company': 'Pumo Technovation',
                'period': '09/2025 – Present',
                'location': 'Chennai',
                'points': [
                    'Delivered hands-on training to 50+ learners in HTML, CSS, JavaScript, React, Python, Django, and SQL.',
                    'Mentored students through real-world full stack project development, debugging, and deployment workflows.',
                ],
            },
            {
                'role': 'Social Media Manager',
                'company': 'Stu-X Academy',
                'period': '09/2024 – 01/2025',
                'location': 'Coimbatore',
                'points': [
                    'Managed 3+ social media platforms, increasing audience engagement by 25% through consistent content and analytics tracking.',
                ],
            },
        ],
        'education': [
            {
                'degree': 'B.Tech – Artificial Intelligence and Data Science',
                'school': 'KIT - Kalaignarkarunanidhi Institute Of Technology',
                'period': '2021 – 2025',
                'location': 'Coimbatore',
                'score': 'CGPA: 8.6 / 10',
            },
            {
                'degree': 'Higher Secondary Certificate',
                'school': 'Sri Ayyan Vidyasharam Hr Sec School',
                'period': '2020 – 2021',
                'location': 'Vellathur, R.K.Pet',
                'score': 'Completed',
            },
        ],
        'projects': [
            {
                'title': 'Personal Portfolio Website',
                'category': 'django',
                'tag': 'Django Full Stack',
                'description': (
                    'Designed and deployed a gold-themed interactive portfolio website using '
                    'Python, Django, HTML, CSS, and JavaScript. Includes particle animations, '
                    'resume download, project filters, and a Gmail SMTP contact form on Vercel.'
                ),
                'tech': ['Python', 'Django', 'HTML5', 'CSS3', 'JavaScript', 'Vercel'],
                'url': 'https://thirumal-portfolio-liard.vercel.app/',
                'icon': 'fa-crown',
            },
            {
                'title': 'Vegetable Market',
                'category': 'frontend',
                'tag': 'Frontend Web App',
                'description': (
                    'Developed a responsive Vegetable Market website using HTML, CSS, Bootstrap, '
                    'and JavaScript. Implemented dynamic features and ensured cross-device '
                    'compatibility with a user-friendly UI.'
                ),
                'tech': ['HTML5', 'CSS3', 'Bootstrap', 'JavaScript'],
                'url': 'https://thirumal092003.github.io/vegetable-market/',
                'icon': 'fa-carrot',
            },
            {
                'title': 'Tomato Website',
                'category': 'react',
                'tag': 'React.js App',
                'description': (
                    'Built a React-based street food website featuring rolls and popular snacks '
                    'with a modern, responsive design. Focused on component-based architecture '
                    'and smooth user interactions.'
                ),
                'tech': ['React.js', 'JavaScript', 'CSS3', 'Vercel'],
                'url': 'https://food-dev-teal.vercel.app/',
                'icon': 'fa-utensils',
            },
            {
                'title': 'To-Do Application',
                'category': 'django',
                'tag': 'Django Full Stack',
                'description': (
                    'Built a task management To-Do application using Django, enabling users to '
                    'add, update, and delete tasks. Focused on backend logic, database operations, '
                    'and clean application structure.'
                ),
                'tech': ['Python', 'Django', 'HTML', 'CSS'],
                'url': 'https://thirumal092003.github.io/Todo/',
                'icon': 'fa-check-double',
            },
            {
                'title': 'Student Attendance System',
                'category': 'django',
                'tag': 'Django Full Stack',
                'description': (
                    'Developed a web-based attendance management system using Django. Implemented '
                    'student management, attendance tracking, CRUD operations, and database integration.'
                ),
                'tech': ['Python', 'Django', 'HTML', 'CSS', 'CRUD'],
                'url': 'https://thirumal092003.github.io/Student-Attendance-System/',
                'icon': 'fa-user-check',
            },
        ],
        'achievements': [
            {
                'icon': 'fa-trophy',
                'title': 'Department Leadership & Top Performer',
                'description': (
                    'Organized and led department-level events, acting as a bridge between students '
                    'and the HOD to relay feedback and drive timely resolutions — recognized as a '
                    'top performer in performance reviews for leadership.'
                ),
            },
            {
                'icon': 'fa-chalkboard-user',
                'title': '500+ Students Workshop Impact',
                'description': (
                    'Delivered technical skills workshops as a freelance trainer with Pumo '
                    'Technovation, reaching 500+ students across 3+ colleges, sharing insights with '
                    'HOD and staff while expanding professional networks.'
                ),
            },
        ],
        'certificates': [
            {
                'issuer': 'Coursera (IBM)',
                'title': 'Intro to Web Development with HTML, CSS, JS',
                'icon': 'fa-certificate',
            },
            {
                'issuer': 'Udemy SQL',
                'title': 'MySQL for Data Analytics and Business Intelligence',
                'icon': 'fa-database',
            },
            {
                'issuer': 'Infosys Springboard',
                'title': 'Python Foundation Certification',
                'icon': 'fa-python',
            },
        ],
    }
    return render(request, 'portfolio/index.html', context)


@require_POST
def contact_submit(request):
    try:
        data = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'Invalid JSON payload.'}, status=400)

    name = (data.get('name') or '').strip()
    email = (data.get('email') or '').strip()
    subject = (data.get('subject') or '').strip()
    message = (data.get('message') or '').strip()

    if not all([name, email, subject, message]):
        return JsonResponse(
            {'status': 'error', 'message': 'Please fill in all fields.'},
            status=400,
        )

    # Save to DB when writable (local dev); Vercel serverless filesystem is read-only
    try:
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message,
        )
    except Exception:
        pass

    # Send email notification if SMTP credentials are configured
    if not (settings.SMTP_USER and settings.SMTP_PASSWORD):
        return JsonResponse(
            {
                'status': 'error',
                'message': 'Email credentials are not configured on the server (missing EMAIL_HOST_USER or EMAIL_HOST_PASSWORD).',
            },
            status=500,
        )

    try:
        body = (
            f"New Portfolio Contact Message\n"
            f"-----------------------------\n"
            f"Name: {name}\n"
            f"Email: {email}\n"
            f"Subject: {subject}\n\n"
            f"Message:\n{message}\n"
        )
        send_mail(
            subject=f"[Portfolio] {subject}",
            message=body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_RECEIVER_EMAIL],
            fail_silently=False,
        )
    except Exception as exc:
        return JsonResponse(
            {
                'status': 'error',
                'message': f'Email failed to send: {exc}',
            },
            status=500,
        )

    return JsonResponse({
        'status': 'success',
        'email_sent': True,
        'message': f'Thank you, {name}! Your message has been sent to my email.',
    })


def download_resume(request):
    resume_path = Path(settings.BASE_DIR) / 'portfolio' / 'static' / 'portfolio' / 'resume' / 'Thirumal_P_Resume.pdf'
    if not resume_path.exists():
        raise Http404('Resume file not found. Place your PDF at portfolio/static/portfolio/resume/Thirumal_P_Resume.pdf')
    return FileResponse(
        open(resume_path, 'rb'),
        as_attachment=True,
        filename='Thirumal_P_Resume.pdf',
    )
