
from django.shortcuts import render, redirect
from django.core.mail import send_mail, EmailMultiAlternatives
from django.conf import settings
from django.contrib import messages
from django.utils.html import escape

from .models import PortfolioAccount, Skill, Project


def home(request):
    skills = Skill.objects.all()
    projects = Project.objects.all()

    return render(request, 'index.html', {
        'skills': skills,
        'projects': projects
    })


def portfolio_login(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        account = PortfolioAccount.objects.filter(
            username=username
        ).first()

        if account and account.check_password(password):
            request.session['portfolio_account_id'] = account.id
            request.session['portfolio_username'] = account.username

            return redirect('portfolio_home')

        error = 'Invalid username or password.'

    return render(request, 'portfolio_login.html', {
        'error': error
    })


def portfolio_logout(request):
    request.session.pop('portfolio_account_id', None)
    request.session.pop('portfolio_username', None)

    return redirect('portfolio_login')


# Contact Form Email
def contact(request):

    if request.method != 'POST':
        return redirect('portfolio_home')

    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    subject = request.POST.get('subject', '').strip()
    user_message = request.POST.get('message', '').strip()

    if not all([name, email, subject, user_message]):
        messages.error(request, 'Please fill in all fields.')
        return redirect('portfolio_home')

    try:

        # Email to Website Owner
        send_mail(
            subject=f'📩 New Portfolio Inquiry: {subject}',
            message=(
                f'Hello Rajat,\n\n'
                f'You have received a new message through your portfolio website.\n\n'

                f'━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n'
                f'CONTACT DETAILS\n'
                f'━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n'

                f'Name: {name}\n'
                f'Email: {email}\n'
                f'Subject: {subject}\n\n'

                f'MESSAGE\n'
                f'━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n'

                f'{user_message}\n\n'

                f'━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n'
                f'ACTION REQUIRED\n\n'

                f'Please review this inquiry and get in touch '
                f'with the sender at your earliest convenience.\n\n'

                f'Best Regards,\n'
                f'Portfolio Contact System'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=['rajatk1852000@gmail.com'],
            fail_silently=False,
        )

        # HTML Confirmation Email to Visitor

        safe_name = escape(name)
        safe_email = escape(email)
        safe_subject = escape(subject)
        safe_message = escape(user_message).replace('\n', '<br>')

        html_message = f"""
        <!DOCTYPE html>
        <html>
        <body style="margin:0; padding:25px; background-color:#f4f4f8;
                     font-family:Arial,sans-serif;">

            <div style="max-width:600px; margin:auto; background:#ffffff;
                        border-radius:12px; overflow:hidden;
                        border:1px solid #eeeeee;">

                <div style="background:#1f2937; padding:30px;
                            text-align:center; color:#ffffff;">

                    <h1 style="margin:0; color:#fbbf24;">
                        🎉 Thank You!
                    </h1>

                    <p style="margin:12px 0 0; font-size:16px;">
                        Your message has been received successfully.
                    </p>
                </div>

                <div style="padding:30px; color:#333333;">

                    <h2 style="color:#1f2937;">
                        Hi {safe_name}! 👋
                    </h2>

                    <p style="line-height:1.7;">
                        Thank you for reaching out through my portfolio
                        website. I truly appreciate your interest! 😊
                    </p>

                    <div style="background:#f9fafb; padding:20px;
                                border-radius:8px; margin:25px 0;">

                        <h3 style="color:#b7791f; margin-top:0;">
                            📩 Your Contact Details
                        </h3>

                        <p><strong>👤 Name:</strong> {safe_name}</p>
                        <p><strong>📧 Email:</strong> {safe_email}</p>
                        <p><strong>📝 Subject:</strong> {safe_subject}</p>

                        <hr style="border:0; border-top:1px solid #dddddd;">

                        <p><strong>💬 Your Message:</strong></p>

                        <p style="line-height:1.7; color:#555555;">
                            {safe_message}
                        </p>
                    </div>

                    <h3 style="color:#b7791f;">
                        ⏳ What Happens Next?
                    </h3>

                    <p style="line-height:1.7;">
                        I will review your message and get back to you
                        as soon as possible.
                    </p>

                    <p style="line-height:1.7;">
                        Thank you once again for connecting with me! 🙏
                    </p>

                    <div style="border-top:1px solid #eeeeee;
                                padding-top:20px; margin-top:25px;">

                        <p style="margin-bottom:5px;">
                            Best Regards,
                        </p>

                        <h3 style="color:#b7791f; margin:5px 0;">
                            ✨ Rajat Kumar
                        </h3>

                        <p style="color:#666666; margin-top:5px;">
                            🐍 Python Django Developer
                        </p>

                    </div>
                </div>

                <div style="background:#1f2937; color:#ffffff;
                            text-align:center; padding:15px;
                            font-size:13px;">

                    🌐 Thank you for visiting my portfolio!

                </div>

            </div>

        </body>
        </html>
        """

        plain_message = (
            f'Hi {name}!\n\n'
            f'Thank you for contacting me through my portfolio website.\n\n'
            f'I have received your message and will get back to you soon.\n\n'
            f'Best Regards,\n'
            f'Rajat Kumar\n'
            f'Python Django Developer'
        )

        visitor_email = EmailMultiAlternatives(
            subject='🎉 Thank You for Contacting Me!',
            body=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[email],
        )

        visitor_email.attach_alternative(
            html_message,
            'text/html'
        )

        visitor_email.send()

        messages.success(
            request,
            'Your message has been sent successfully!'
        )

    except Exception as e:

        print('Contact Email Error:', str(e))

        messages.error(
            request,
            'Sorry, your message could not be sent. Please try again later.'
        )

    return redirect('portfolio_home')


def portfolio_skills(request):
    account_id = request.session.get('portfolio_account_id')

    if not account_id:
        return redirect('portfolio_login')

    skills = Skill.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        icon = request.POST.get('icon')
        duration = request.POST.get('duration')

        Skill.objects.create(
            name=name,
            icon=icon,
            duration=duration
        )

        return redirect('portfolio_skills')

    return render(request, 'portfolio_skills.html', {
        'skills': skills
    })


def portfolio_skill_delete(request, skill_id):
    account_id = request.session.get('portfolio_account_id')

    if not account_id:
        return redirect('portfolio_login')

    if request.method == 'POST':
        skill = Skill.objects.get(id=skill_id)
        skill.delete()

    return redirect('portfolio_skills')


def portfolio_projects(request):
    account_id = request.session.get('portfolio_account_id')

    if not account_id:
        return redirect('portfolio_login')

    projects = Project.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')
        description = request.POST.get('description')
        live_demo_url = request.POST.get('live_demo_url')
        github_url = request.POST.get('github_url')

        Project.objects.create(
            name=name,
            image=image,
            description=description,
            live_demo_url=live_demo_url,
            github_url=github_url
        )

        return redirect('portfolio_projects')

    return render(request, 'portfolio_projects.html', {
        'projects': projects
    })


def portfolio_project_delete(request, project_id):
    account_id = request.session.get('portfolio_account_id')

    if not account_id:
        return redirect('portfolio_login')

    if request.method == 'POST':
        project = Project.objects.get(id=project_id)
        project.delete()

    return redirect('portfolio_projects')
