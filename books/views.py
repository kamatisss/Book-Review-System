from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Book
from .serializers import BookSerializer

class BookListView(APIView):
    """
    Handles viewing all books and adding a new book.
    """
    def get(self, request):
        # GET -> return all books
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

    def post(self, request):
        # POST -> add new book
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid(): # Validates input data
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BookDetailView(APIView):
    """
    (Optional) Handles retrieving and deleting a specific book.
    """
    def get(self, request, pk):
        # GET -> retrieve one book
        book = get_object_or_404(Book, pk=pk)
        serializer = BookSerializer(book)
        return Response(serializer.data)

    def delete(self, request, pk):
        # DELETE -> delete book
        book = get_object_or_404(Book, pk=pk)
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)