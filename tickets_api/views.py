from django.shortcuts import render
from django.http import JsonResponse
from .models import Guest, Movie, Reservation, post
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import GuestSerializer, MovieSerializer, ReservationSerializer,postSerializer
from rest_framework import status,filters
from rest_framework.views import APIView 
from rest_framework import generics,mixins,viewsets,filters,status
from rest_framework.authentication import BasicAuthentication,TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .permissions import isAuthorOrReadOnly

#FBV without REST framework
# This view returns a JSON response without using Django REST framework.
def no_rest_no_model(request):
    guests=[
        {
            'id':1,
            'name':'Anis',
            'mobile':24588,
        },
        {
            'id':2,
            'name':'Ais',
            'mobile':94552,
        }
    ]
    return JsonResponse(guests, safe=False)


#no rest framework from model
def no_rest_from_model(request):
    data=Guest.objects.all()
    response={
        'guests': list(data.values('name', 'mobile'))
    }
    return JsonResponse(response)

#3 using rest framework
#function based view
# get post
@api_view(['POST','GET'])
def List(request):
    #GET
    if request.method == 'GET':
        guests=Guest.objects.all()
        serializer=GuestSerializer(guests,many=True)
        return Response(serializer.data)
    #POST
    elif request.method == 'POST':
        serializer=GuestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
#GET PUT DELETE
@api_view(['GET', 'PUT', 'DELETE'])
def detail(request,pk):
    try:
        guest=Guest.objects.get(pk=pk)
    except Guest.DoesNotExist:
        return Response("error: ",status=status.HTTP_404_NOT_FOUND)
    #GET
    if request.method=='GET':
        serializer=GuestSerializer(guest)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method=='PUT':
        serializer=GuestSerializer(guest,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    #DELETE
    elif request.method=='DELETE':
        guest.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

#5 cbv class based view with rest 
#get and post 
class cbv_list(APIView):
    #GET
    def get(self,request):
        guests=Guest.objects.all()
        serializer=GuestSerializer(guests,many=True)
        return Response(serializer.data)
    #POST
    def post(self,request):
        serializer=GuestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


#6 cbv class based view with rest and pk
#get and post 

class cbv_pk(APIView):

    def get_object(self, pk):
        try:
            return Guest.objects.get(pk=pk)
        except Guest.DoesNotExist:
            return None

    def get(self, request, pk):
        guest = self.get_object(pk)
        if guest is None:
            return Response({"error": "Guest not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = GuestSerializer(guest)
        return Response(serializer.data)

    def put(self, request, pk):
        guest = self.get_object(pk)
        if guest is None:
            return Response({"error": "Guest not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = GuestSerializer(guest, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        guest = self.get_object(pk)
        if guest is None:
            return Response({"error": "Guest not found"}, status=status.HTTP_404_NOT_FOUND)
        guest.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


#7 Mixins
#mixins list
class mixins_list(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset=Guest.objects.all()
    serializer_class=GuestSerializer

    def get(self,request):
        return self.list(request)
    def post(self,request):
        return self.create(request)

#7 Mixins
#mixins list get put delete
class mixins_pk(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView ):
    queryset=Guest.objects.all()
    serializer_class=GuestSerializer

    def get(self,request,pk):
        return self.retrieve(request,pk=pk)
    def put(self,request,pk):
        return self.update(request,pk=pk)
    def delete(self,request,pk):
        return self.destroy(request,pk=pk)



#8 generics get post
class generic_list(generics.ListCreateAPIView):
    queryset=Guest.objects.all()
    serializer_class = GuestSerializer


#8 generics get put delete
class generic_pk(generics.RetrieveUpdateDestroyAPIView):
    queryset=Guest.objects.all()
    serializer_class = GuestSerializer




#9 viewsets
class viewsets_guest(viewsets.ModelViewSet):
    queryset= Guest.objects.all()
    serializer_class = GuestSerializer

class viewsets_Movie(viewsets.ModelViewSet):
    queryset= Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = [filters.SearchFilter]
    search_fields=['movie']

class viewsets_reservation(viewsets.ModelViewSet):
    queryset= Reservation.objects.all()
    serializer_class = ReservationSerializer

#10 find movie  fbv
@api_view(['GET'])
def find_movie(request):
    movie=request.query_params.get('movie', None)
    hall=request.query_params.get('hall', None)
    movies=Movie.objects.filter(movie=movie)
    serializer=MovieSerializer(movies,many=True)
    if serializer.data:
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response({"error": "Movie not found"}, status=status.HTTP_404_NOT_FOUND)


#11 create new reservation
@api_view(['POST'])
def create_reservation(request):
    serializer=ReservationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#12 post author
class post_pk(generics.RetrieveUpdateDestroyAPIView):
    permission_classes= [isAuthorOrReadOnly]
    queryset=post.objects.all()
    serializer_class = postSerializer
