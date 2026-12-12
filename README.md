# Django REST Framework exercises

Practice project implementing a cinema reservation API with Django REST Framework. The data models cover guests, movies and reservations, with an additional post model.

The project explores function-based views, class-based views, mixins, generic views, viewsets and token authentication.

## Source

- [tickets_api/models.py](tickets_api/models.py): data models.
- [tickets_api/views.py](tickets_api/views.py): API views.
- [tickets_api/serializers.py](tickets_api/serializers.py): serializers.
- [config/urls.py](config/urls.py): route definitions.

The viewset routes are under `/rest/viewsets/`, and token authentication is exposed at `/api-token-auth/`.

Dependencies are listed in [requirements.txt](requirements.txt). Use a separate local database and review the development settings before running the project. This repository is a learning exercise, not a production service.
