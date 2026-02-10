from django.shortcuts import render

# Create your views here.

def home_view(request):
    """Home page with portfolio introduction"""
    return render(request, 'home.html')


def about_view(request):
    """About page with personal details"""
    name = 'Sumit Kumar'
    title = 'Full Stack Developer'
    description = 'I am a passionate developer with expertise in Django, Python, JavaScript, and modern web technologies.'
    skills = ['Python', 'Django', 'HTML/CSS', 'JavaScript', 'SQL', 'Git']
    education = 'Bachelor of Technology in Computer Science'
    experience = '1 years of experience in web development'
    
    context = {
        'name': name,
        'title': title,
        'description': description,
        'skills': skills,
        'education': education,
        'experience': experience
    }
    
    return render(request, 'about.html', context)


def projects_view(request):
    """Projects showcase page"""
    project_type = 'web_development'
    
    project1_title = 'E-Commerce Website'
    project1_desc = 'Built a fully functional e-commerce platform using Django with payment integration, user authentication, and admin dashboard.'
    project1_tech = 'Django, PostgreSQL, Bootstrap, Stripe API'
    
    project2_title = 'News Portal Application'
    project2_desc = 'Created a dynamic news portal with category-based filtering, real-time updates, and responsive design.'
    project2_tech = 'Django, SQLite, HTML/CSS, JavaScript'
    
    project3_title = 'Portfolio Website'
    project3_desc = 'Designed and developed a modern portfolio website with smooth animations, contact form, and blog section.'
    project3_tech = 'Django, Bootstrap, jQuery, Email Integration'
    
    my_list = {
        'project_type': project_type,
        'project1_title': project1_title,
        'project1_desc': project1_desc,
        'project1_tech': project1_tech,
        'project2_title': project2_title,
        'project2_desc': project2_desc,
        'project2_tech': project2_tech,
        'project3_title': project3_title,
        'project3_desc': project3_desc,
        'project3_tech': project3_tech
    }
    
    return render(request, 'projects.html', my_list)


def blog_view(request):
    """Blog listing page"""
    category = 'technology'
    
    blog1_title = 'Getting Started with Django Framework'
    blog1_content = 'Django is a high-level Python web framework that enables rapid development of secure and maintainable websites. Learn the basics and best practices for building web applications.'
    blog1_date = 'January 15, 2026'
    
    blog2_title = 'Modern JavaScript: ES6 Features You Should Know'
    blog2_content = 'JavaScript ES6 introduced powerful features like arrow functions, destructuring, spread operators, and async/await. Master these concepts to write cleaner code.'
    blog2_date = 'January 20, 2026'
    
    blog3_title = 'Database Optimization Tips for Better Performance'
    blog3_content = 'Learn essential database optimization techniques including indexing, query optimization, caching strategies, and connection pooling for faster application performance.'
    blog3_date = 'January 25, 2026'
    
    my_list = {
        'category': category,
        'blog1_title': blog1_title,
        'blog1_content': blog1_content,
        'blog1_date': blog1_date,
        'blog2_title': blog2_title,
        'blog2_content': blog2_content,
        'blog2_date': blog2_date,
        'blog3_title': blog3_title,
        'blog3_content': blog3_content,
        'blog3_date': blog3_date
    }
    
    return render(request, 'blog.html', my_list)


def contact_view(request):
    """Contact page with information"""
    email = 'sumitbarnwal844@email.com'
    phone = '+91 9279806016'
    linkedin = 'https://www.linkedin.com/in/sumitkumarbarnwal/'
    github = 'https://github.com/Sumit212121'
    location = 'Noida , India'
    
    context = {
        'email': email,
        'phone': phone,
        'linkedin': linkedin,
        'github': github,
        'location': location
    }
    
    return render(request, 'contact.html', context)