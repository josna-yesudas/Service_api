from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.permissions import AllowAny,IsAuthenticated

from rest_framework.authentication import BasicAuthentication,TokenAuthentication

from rest_framework.response import Response

from service_app.serializers import UserRegisterSerializer,ServiceRequestSerializer

from rest_framework import status

from django.shortcuts import get_object_or_404

from service_app.models import ServiceRequestModel

from rest_framework.authtoken.models import Token

# Create your views here.

class UserRegisterView(APIView):

    permission_classes = [AllowAny]

    def post(self,request):

        serializer = UserRegisterSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):

        authentication_classes = [BasicAuthentication]

        permission_classes = [IsAuthenticated]

        
        def post(self,request):
             
             user = request.user

             token,create = Token.objects.get_or_create(user=user)

             return Response({"message":"login success","token":token.key},status=status.HTTP_200_OK)



class ServiceAddListView(APIView):
     
     authentication_classes = [TokenAuthentication]

     permission_classes = [IsAuthenticated]

     def post(self,request):
          
          serializer = ServiceRequestSerializer(data = request.data)

          if serializer.is_valid():
               
               serializer.save(user=request.user)

               return Response(serializer.data,status=status.HTTP_201_CREATED)
          
          return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)
     
     
     def get(self,request):

          services = ServiceRequestModel.objects.filter(user=request.user)

          serializer = ServiceRequestSerializer(services,many = True)

          return Response(serializer.data,status=status.HTTP_200_OK)
     

class ServiceretrieveupdatedeleteView(APIView):

     authentication_classes = [TokenAuthentication]

     permission_classes = [IsAuthenticated]

     def get(self,request,**kwargs):

          id = kwargs.get("pk")

          services = get_object_or_404(ServiceRequestModel,id = id,user=request.user)

          serializer = ServiceRequestSerializer(services,many=False)

          return Response(serializer.data,status=status.HTTP_200_OK)
     
     def put(self,request,**kwargs):

          id = kwargs.get("pk")

          services = get_object_or_404(ServiceRequestModel,id = id,user=request.user)

          serializer = ServiceRequestSerializer(services,data=request.data)

          if serializer.is_valid():

               serializer.save()

               return Response(serializer.data,status=status.HTTP_200_OK)
        
          return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     
     def delete(self,request,**kwargs):

          id = kwargs.get("pk")

          services = get_object_or_404(ServiceRequestModel,id=id,user=request.user)

          services.delete()

          return Response({"message":"Object deleted succssfully"},status=status.HTTP_200_OK)
     


class ServiceFilterbyPriority(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]

    def get(self,request):

        priority = request.query_params.get('priority')

        services = ServiceRequestModel.objects.filter(user=request.user)

        data = services.filter(priority__icontains = priority)

        serializer = ServiceRequestSerializer(data, many = True)

        return Response(serializer.data,status=status.HTTP_200_OK)


 



     

    







     
             
             


        


