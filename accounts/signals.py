from django.db.models.signals import post_save
from django.dispatch import receiver
# from notifications.signals import notify
# from notifications.models import Notification


# from .models import Social

# @receiver(post_save, sender=Social)
# def send_social_notification(sender, instance, created, **kwargs):
# 	if created:
# 		existing_notification = Notification.objects.filter(
# 			recipient=instance.user,
# 			verb='followed',
# 			sender=instance.user,
# 			target=instance.user
# 		)

# 		if existing_notification.exists():
# 			pass
# 		else:
# 			# Create a new notification for the user
# 			message = f"{instance.user.username} has followed you."
# 			notify.send(
# 				sender=instance.user,
# 				recipient=instance.user,
# 				verb='followed',
# 				target=instance.user,
# 				description=message
# 			)