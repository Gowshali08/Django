from django.core.mail import send_mail
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils.html import strip_tags


def send_email_view(email):
    subject = 'you New order and payment is successful'
    message = 'stay awake and wait for your order and enjoy'
    from_email = 'gowshali09@gmail.com'# 
    recipient_list = [email] # email address of the recipient

    #  render HTML email from template
    html_message= render_to_string('email_template.html')
    #  create plain text version of stripping html 
    plain_message = strip_tags(html_message)

    try:
        send_mail(
            subject = subject,
            message = message,
            from_email = from_email,
            recipient_list=recipient_list,
            html_message=html_message,
            fail_silently=False,

        )
        return HttpResponse("email sent succesfully")
    except Exception as e:
        return HttpResponse(f"Error sending email:{str(e)}")