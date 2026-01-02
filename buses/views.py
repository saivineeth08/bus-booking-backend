from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Route
from .serializers import RouteSearchSerializer


class RouteSearchView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        source = request.query_params.get('source')
        destination = request.query_params.get('destination')
        date = request.query_params.get('date')

        routes = Route.objects.all()

        if source:
            routes = routes.filter(source__iexact=source)
        if destination:
            routes = routes.filter(destination__iexact=destination)
        if date:
            routes = routes.filter(date=date)

        serializer = RouteSearchSerializer(routes, many=True)
        return Response(serializer.data)
