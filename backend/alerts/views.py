"""
Views for Climate Alert SMS API
"""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from .services import SMSService, ClimateAlertSMS


@api_view(['POST'])
@permission_classes([AllowAny])  # Change to IsAuthenticated in production
def send_sms(request):
    """
    Send a single SMS
    
    POST /api/alerts/send-sms/
    {
        "mobile": "+254712345678",
        "message": "Your message here"
    }
    """
    mobile = request.data.get('mobile')
    message = request.data.get('message')
    
    if not mobile or not message:
        return Response(
            {"error": "Both 'mobile' and 'message' are required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    sms_service = SMSService()
    result = sms_service.send_sms(mobile, message)
    
    if result.get('success'):
        return Response(result, status=status.HTTP_200_OK)
    return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])  # Change to IsAuthenticated in production
def send_bulk_sms(request):
    """
    Send SMS to multiple recipients
    
    POST /api/alerts/send-bulk-sms/
    {
        "recipients": ["+254712345678", "+254798765432"],
        "message": "Your message here"
    }
    """
    recipients = request.data.get('recipients', [])
    message = request.data.get('message')
    
    if not recipients or not message:
        return Response(
            {"error": "Both 'recipients' (list) and 'message' are required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    sms_service = SMSService()
    result = sms_service.send_bulk_sms(recipients, message)
    
    return Response(result, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])  # Change to IsAuthenticated in production
def send_drought_alert(request):
    """
    Send drought warning SMS
    
    POST /api/alerts/drought/
    {
        "mobile": "+254712345678",
        "rainfall_deficit": -44,
        "region": "Kericho County"
    }
    """
    mobile = request.data.get('mobile')
    rainfall_deficit = request.data.get('rainfall_deficit', 0)
    region = request.data.get('region', 'Your Region')
    
    if not mobile:
        return Response(
            {"error": "'mobile' is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    alert_service = ClimateAlertSMS()
    result = alert_service.send_drought_alert(mobile, rainfall_deficit, region)
    
    if result.get('success'):
        return Response(result, status=status.HTTP_200_OK)
    return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])  # Change to IsAuthenticated in production
def send_ndvi_alert(request):
    """
    Send vegetation stress alert SMS
    
    POST /api/alerts/ndvi/
    {
        "mobile": "+254712345678",
        "ndvi_value": 0.28,
        "region": "Kericho County"
    }
    """
    mobile = request.data.get('mobile')
    ndvi_value = request.data.get('ndvi_value', 0)
    region = request.data.get('region', 'Your Region')
    
    if not mobile:
        return Response(
            {"error": "'mobile' is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    alert_service = ClimateAlertSMS()
    result = alert_service.send_ndvi_alert(mobile, ndvi_value, region)
    
    if result.get('success'):
        return Response(result, status=status.HTTP_200_OK)
    return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])  # Change to IsAuthenticated in production
def send_insurance_alert(request):
    """
    Send insurance threshold trigger alert SMS
    
    POST /api/alerts/insurance/
    {
        "mobile": "+254712345678",
        "trigger_type": "Rainfall Index",
        "current_value": "45mm",
        "threshold": "< 60mm/month"
    }
    """
    mobile = request.data.get('mobile')
    trigger_type = request.data.get('trigger_type', 'Climate Index')
    current_value = request.data.get('current_value', 'N/A')
    threshold = request.data.get('threshold', 'N/A')
    
    if not mobile:
        return Response(
            {"error": "'mobile' is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    alert_service = ClimateAlertSMS()
    result = alert_service.send_insurance_trigger_alert(
        mobile, trigger_type, current_value, threshold
    )
    
    if result.get('success'):
        return Response(result, status=status.HTTP_200_OK)
    return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])  # Change to IsAuthenticated in production
def send_planting_advisory(request):
    """
    Send planting window advisory SMS
    
    POST /api/alerts/planting/
    {
        "mobile": "+254712345678",
        "crop": "Maize",
        "window": "Dec 15-25",
        "region": "Kericho County"
    }
    """
    mobile = request.data.get('mobile')
    crop = request.data.get('crop', 'Crop')
    window = request.data.get('window', 'TBD')
    region = request.data.get('region', 'Your Region')
    
    if not mobile:
        return Response(
            {"error": "'mobile' is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    alert_service = ClimateAlertSMS()
    result = alert_service.send_planting_advisory(mobile, crop, window, region)
    
    if result.get('success'):
        return Response(result, status=status.HTTP_200_OK)
    return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])  # Change to IsAuthenticated in production
def send_climate_alert(request):
    """
    Send custom climate alert SMS
    
    POST /api/alerts/climate/
    {
        "mobile": "+254712345678",
        "title": "Weather Update",
        "message": "Heavy rainfall expected in the next 48 hours."
    }
    """
    mobile = request.data.get('mobile')
    title = request.data.get('title', 'Climate Alert')
    message_body = request.data.get('message', '')
    
    if not mobile or not message_body:
        return Response(
            {"error": "'mobile' and 'message' are required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    alert_service = ClimateAlertSMS()
    result = alert_service.send_custom_alert(mobile, title, message_body)
    
    if result.get('success'):
        return Response(result, status=status.HTTP_200_OK)
    return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
