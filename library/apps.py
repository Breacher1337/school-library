from django.apps import AppConfig
from django.core.signals import request_finished

class LibraryConfig(AppConfig):
	default_auto_field = 'django.db.models.BigAutoField'
	name = 'library'
	icon_name = "library_books"

	def ready(self) -> None:
		from . import signals
		
	

