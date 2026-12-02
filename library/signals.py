from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.utils import timezone



from aclc_library import settings


from .models import Loan, Reservation

@receiver(post_save, sender=Loan)
def send_loan_notification(sender, instance, created, **kwargs):
	if created:
		# Create a new notification for the user

		html_message = render_to_string('library/loan/email.html', {'instance': instance})

		send_mail(
		f'Loaned book:  {instance.book.title}',
		message=strip_tags(html_message),
		from_email=settings.EMAIL_HOST_USER,
		recipient_list=[instance.loaner.email],
		fail_silently=False,
		html_message=html_message,
		)

@receiver(post_save, sender=Loan)
def update_book_availability(sender, instance, created, **kwargs):
	if created:
		instance.book.available_copies -= 1
		instance.book.loaned_copies += 1
		instance.book.save()

	



@receiver(post_save, sender=Reservation)
def send_reservation_notification(sender, instance, created, **kwargs):
	if created:
		# Create a new notification for the user
		html_message = render_to_string('library/reservation/email.html', {'instance': instance})
		send_mail(
			f'Reserved book: {instance.book.title}',
			message=strip_tags(html_message),
			from_email=settings.EMAIL_HOST_USER,
			recipient_list=[instance.user.email],
			fail_silently=False,
			html_message=html_message,
		)
	
	if instance.status == 'cancelled':
		instance.send_cancellation_email()

	if instance.status == 'confirmed':
		instance.send_confirmation_email()
		
