from rest_framework import generics, permissions, views
from rest_framework.response import Response
from user.serializers import JoySerializer

# Create your views here.
class JoyView(generics.GenericAPIView):
    serializer_class = JoySerializer
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response(data={"message": "user is valid"}, status=200)
    def patch(self, request):
        Serializer = self.serializer_class(data=request.data)
        Serializer.is_valid(raise_exception=True)
        return Response(data={"message": "user updated"}, status=201)
