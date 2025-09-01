from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .storage import load_data, save_data
from .serializers import ActionSerializer

@api_view(['GET', 'POST'])
def action_list(request):
    data = load_data()

    if request.method == 'GET':
        serializer = ActionSerializer(data, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = ActionSerializer(data=request.data)
        if serializer.is_valid():
            new_item = serializer.validated_data
            new_item['id'] = max([a['id'] for a in data], default=0) + 1
            data.append(new_item)
            save_data(data)
            # serialize again to make sure date is string
            return Response(ActionSerializer(new_item).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def action_detail(request, id):
    data = load_data()
    item = next((a for a in data if a['id'] == id), None)
    if not item:
        return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(ActionSerializer(item).data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = ActionSerializer(item, data=request.data, partial=True)
        if serializer.is_valid():
            updated_item = serializer.validated_data
            item.update(updated_item)
            save_data(data)
            return Response(ActionSerializer(item).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        data.remove(item)
        save_data(data)
        return Response(status=status.HTTP_204_NO_CONTENT)
