from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import pandas as pd

@api_view(['POST'])
def process_uploaded_file(request):
    """
    Nhan mot file CSV duoc tai len, doc bang Pandas va tra ve JSON
    """
    
    if 'file' not in request.FILES: 
        return Reponse({"error": "No file was submitted."}, status = status.HTTP_400_BAD_REQUEST)
    
    file = request.FILES['file']
    
    if not file.name.endswith('.csv'):
        return Response({"error": "File is not a CSV"}, status = status.HTTP_400_BAD_REQUEST)
    
    try:
        df = pd.read_csv(file)
        
        data = df.to_dict(orient = 'records')
        
        print("Done.")
        print(df.head())
        
        return Response(data, status = status.HTTP_200_OK)
    
    except Exception as e: 
        return Response({"error": f"Error processing file: {e}"}, status = status.HTTP_500_INTERNAL_SERVER_ERROR)


