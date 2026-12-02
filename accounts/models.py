
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator, MinLengthValidator
from django.core.exceptions import ValidationError
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.forms import FileInput


from PIL import Image

# Create your models here.

def validate_avatar_size(image):
	if image.size > 2 * 1024 * 1024:  # 2MB limit
		raise ValidationError('Image size cannot exceed 2MB.')


	if image.height > 230 or image.width > 230:
		raise ValidationError("The image dimensions must be 230x230 or smaller.")
	


def validate_banner_size(image):
	if image.size > 4 * 1024 * 1024:  # 4MB limit
		raise ValidationError('Image size cannot exceed 4MB.')
	

	if image.height > 330 or image.width > 1700:
		raise ValidationError("The image dimensions must be 1700x330 or smaller.")

	

class Profile(models.Model):
	"""A model that extends the default User model with additional fields.
	This model is used for the profile page."""
	user = models.OneToOneField(User, on_delete=models.CASCADE)
	address = models.CharField("User's Address", max_length=254, null=True, blank=True)
	phone_number = models.CharField("User's phone number", max_length=20, null=True, blank=True)
	avatar = models.ImageField(upload_to='user/profile/avatars/', 
					 null=True, 
					 blank=True, 
					 validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png']), 
					 validate_avatar_size], 
					 default='user/profile/avatars/default_avatar.png', 
					 help_text="Allowed Formats: JPEG, JPG, PNG. Max size: 2mb. Required dimensions: 230x230",
					 )
	banner = models.ImageField(upload_to='user/profile/banners/',
					 null=True,
					 blank=True,
					 validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png']),		  		
					 validate_banner_size],
					 default='user/profile/banners/default_banner.png',
					 help_text="Allowed Formats: JPEG, JPG, PNG. Max size: 4mb. Required dimensions: 1700x330",)
	about = models.TextField("User's bio", max_length=500, null=True, blank=True, help_text="A little about yourself...")

	@property
	def avatar_url(self):
		return self.avatar.url if self.avatar else ''

	def __str__(self):
		return self.user.username
	


@receiver(post_save, sender=User)
def create_user_profile(instance, created, **kwargs):
	if created:
		Profile.objects.create(user=instance)
	

User._meta.get_field('username').validators.append(MinLengthValidator(3))


# class Member(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     address = models.CharField("User's Address", max_length=254)
#     phone_number = models.IntegerField("User's phone number")
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return self.user.username

#     @property
#     def is_member(self):
#         return True
	
# class Librarian(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     address = models.CharField("User's Address", max_length=254)
#     phone_number = models.IntegerField("User's phone number")
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return self.user.username
	
#     @property
#     def is_librarian(self):
#         return True

# class Student(models.Model):

#     # image = models.ImageField(upload_to='images/', null=True, blank=True)
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     address = models.CharField("User's Address", max_length=254)
#     phone_number = models.IntegerField("User's phone number")
#     usn =  models.IntegerField("User's USN", null=False)
#     lrn = models.IntegerField("User's LRN")
#     age = models.IntegerField("User's age")
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)


#     STRANDS = (
#         ['ABM', 'Accountacy, Business and Management'],
#         ['STEM', 'Science, Technology, Engineering and Mathematics'],
#         ['HUMMS', 'Humanities and Social Sciences'],
#         ['GAS', 'General Academic Strand'],
#         ['TVL', 'Technical Vocational Livelihood'],
#         ['ICT', 'Information and Communications Technology'],
#         ['HE', 'Home Economics'],
#         ['CSS', 'Computer System Servicing'],
#     )

#     class_strand = models.CharField("User's class strand", choices=STRANDS, max_length=20, null=False, blank=False)


#     def __str__(self):
#         return self.user.username

# class Teacher(models.Model):

#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     address = models.CharField("User's Address", max_length=254)
#     phone_number = models.IntegerField("User's phone number")
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return self.user.username
	
#     def is_teacher(self):
#         return True
