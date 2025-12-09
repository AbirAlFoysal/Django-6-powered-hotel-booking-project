
# class HealthCheckAPI(APIView):
#     permission_classes=(AllowAny,)


#     def get(self, request):
#         data={
#             'message': 'AK HR Service Health Is OK',
#             'method': str(self.request.method).lower()
#         }
#         return Response(data={'data': data}, status=status.HTTP_200_OK)



# class DatabaseHealthCheckAPI(APIView):
#     permission_classes=(AllowAny,)
    
#     def get(self, request):
#         try:
#             employee = Employee.objects.filter().first()
#             data={
#                 'message': 'AK HR Service Database Health Is OK',
#                 'method': str(self.request.method).lower()
#             }
#             logging.info('AK-HR Serveice Database Health is OK')
#             return Response(data={'data': data}, status=status.HTTP_200_OK)
        
#         except:
#             return Response(status=status.HTTP_503_SERVICE_UNAVAILABLE)