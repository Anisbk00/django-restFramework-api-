from django.contrib import admin
from django.urls import path,include
from tickets_api import views
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

# Create a DefaultRouter instance
# This router will automatically create the URL patterns for the viewsets.
router=DefaultRouter()
router.register('guests',views.viewsets_guest)
router.register('movies',views.viewsets_Movie)
router.register('reservation',views.viewsets_reservation)



urlpatterns = [
    path('admin/', admin.site.urls),

    #fbv
    path('django/jsonresponsenomodel/',views.no_rest_no_model, name='no_rest_no_model'),

    #2 
    path('django/jsonresponsenofrommodel/',views.no_rest_from_model, name='no_rest_from_model'),

    #3 get post from rest framework function based view @api_view
    path('rest/fbvList',views.List, name='List'),

    #4 GET PUT DELETE from rest framework function based view @api_view
    path('rest/detail/<int:pk>',views.detail, name='detail'),

    #5 get post from class based view @api_view
    path('rest/cbv',views.cbv_list.as_view(), name='CBVList'),
    
    #6 get post from class based view @api_view
    path('rest/cbv/<int:pk>',views.cbv_pk.as_view(), name='CBVpk'),

    #7 mixins
    path('rest/mixins/',views.mixins_list.as_view(), name='Mixins'),
    path('rest/mixins/<int:pk>',views.mixins_pk.as_view(), name='Mixins_pk'),

    #8 generics
     #7 mixins
    path('rest/generics/',views.generic_list.as_view(), name='generics'),
    path('rest/generics/<int:pk>',views.generic_pk.as_view(), name='generics_pk'),

    #9 viewsets
    path('rest/viewsets/', include(router.urls), name='viewsets_guest'),

    #10 find movie fbv
    path('fbv/find_movie/', views.find_movie, name='find_movie'),

    #11 create new reservation fbv
    path('fbv/create_reservation/', views.create_reservation, name='create_reservation'),

    #12 rest auth api
    path('rest-auth/', include('rest_framework.urls')),

    #13 rest auth token api
    path('api-token-auth/',obtain_auth_token),

    #14 post author generics post_p;
    #path('post/author/', views.post_list.as_view(), name='post_pk'),
    path('post/author/<int:pk>', views.post_pk.as_view(), name='post_pk'),
]   
