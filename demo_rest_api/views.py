from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

import uuid

# Simulación de base de datos local en memoria
data_list = []

# Añadiendo algunos datos de ejemplo para probar el GET
data_list.append({'id': str(uuid.uuid4()), 'name': 'User01', 'email': 'user01@example.com', 'is_active': True})
data_list.append({'id': str(uuid.uuid4()), 'name': 'User02', 'email': 'user02@example.com', 'is_active': True})
data_list.append({'id': str(uuid.uuid4()), 'name': 'User03', 'email': 'user03@example.com', 'is_active': False})  # Ejemplo de item inactivo


class DemoRestApi(APIView):
    name = "Demo REST API"

    def get(self, request, *args, **kwargs):
        active_items = [item for item in data_list if item.get('is_active', False)]
        return Response(active_items, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        data = request.data

        if 'name' not in data or 'email' not in data:
            return Response({'error': 'Faltan campos requeridos.'}, status=status.HTTP_400_BAD_REQUEST)

        data['id'] = str(uuid.uuid4())
        data['is_active'] = True
        data_list.append(data)

        return Response({'message': 'Dato guardado exitosamente.', 'data': data}, status=status.HTTP_201_CREATED)


class DemoRestApiItem(APIView):
    name = "Demo REST API Item"

    def _get_item_by_id(self, item_id):
        for item in data_list:
            if item.get('id') == item_id:
                return item
        return None

    def put(self, request, item_id, *args, **kwargs):
        data = request.data

        if 'id' not in data:
            return Response({'error': 'El campo id es obligatorio.'}, status=status.HTTP_400_BAD_REQUEST)

        item = self._get_item_by_id(item_id)
        if item is None:
            return Response({'error': 'Elemento no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

        if data.get('id') != item_id:
            return Response({'error': 'El id del cuerpo debe coincidir con el identificador de la URL.'}, status=status.HTTP_400_BAD_REQUEST)

        item.clear()
        item.update(data)

        return Response({'message': 'Elemento reemplazado correctamente.', 'data': item}, status=status.HTTP_200_OK)

    def patch(self, request, item_id, *args, **kwargs):
        data = request.data
        item = self._get_item_by_id(item_id)

        if item is None:
            return Response({'error': 'Elemento no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

        for key, value in data.items():
            item[key] = value

        return Response({'message': 'Elemento actualizado parcialmente.', 'data': item}, status=status.HTTP_200_OK)

    def delete(self, request, item_id, *args, **kwargs):
        item = self._get_item_by_id(item_id)

        if item is None:
            return Response({'error': 'Elemento no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

        item['is_active'] = False

        return Response({'message': 'Elemento eliminado lógicamente.', 'data': item}, status=status.HTTP_200_OK)
