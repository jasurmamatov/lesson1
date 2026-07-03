from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from .models import Account
from .serializer import AccountSerializer
from rest_framework.viewsets import ViewSet

def response_model(msg, status_code, data = None):
    return Response({
        'msg': msg,
        'status': status_code,
        'data': data
    })

class  AccountCrud(ViewSet):
    def list(self):
        account = Account.objects.all()
        serializer = AccountSerializer(account, many = True)
        
        
        return response_model('Account list', status.HTTP_200_OK, serializer.data)
    
    
    def create(self, request):
        serializer = AccountSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        
        return response_model('Account create ' , status.HTTP_201_CREATED, serializer.data)
    
    def destroy(self, pk):
        account = Account.objects.filter(pk=pk).first()
        
        
        if not account:
            raise ValidationError({
                'status': status.HTTP_400_BAD_REQUEST,
                'msg':'Account not found'
                
            })
        account.delete()
        
        
        return response_model('Account delete', status.HTTP_204_NO_CONTENT)
    
    def update(self, request, pk):
        account = Account.objects.filter(pk=pk).first()
        
            
        if not account:
            raise ValidationError({
                'status': status.HTTP_400_BAD_REQUEST,
                'msg':'Account not found'
                    
            })
        serializer = AccountSerializer(request, instance = account)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return response_model('Account update', status.HTTP_200_OK,  serializer.data)
    def update(self, request, pk):
            account = Account.objects.filter(pk=pk).first()
            
                
            if not account:
                raise ValidationError({
                    'status': status.HTTP_400_BAD_REQUEST,
                    'msg':'Account not found'
                        
                })
            serializer = AccountSerializer(request, instance = account, partial = True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return response_model('Account update', status.HTTP_200_OK,  serializer.data)
    def retrieve(self, request, pk):
        account = Account.objects.filter(pk=pk).first()
                  
                      
        if not account:
            raise ValidationError({
                'status': status.HTTP_400_BAD_REQUEST,
                'msg':'Account not found'
                              
            })  
        
        serializer = AccountSerializer(account)
        
        return response_model('Account detial', status.HTTP_200_OK, serializer.data)
    
    