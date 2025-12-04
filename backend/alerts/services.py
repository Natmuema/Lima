"""
SMS Service for Climate Alerts using Mobitech API
"""
import requests
import logging
from django.conf import settings

logger = logging.getLogger(__name__)


class SMSService:
    """Service class for sending SMS via Mobitech API"""
    
    API_URL = "https://app.mobitechtechnologies.com/sms/sendsms"
    
    def __init__(self):
        self.api_key = getattr(settings, 'MOBITECH_API_KEY', None)
        self.sender_name = getattr(settings, 'MOBITECH_SENDER_NAME', 'LIMA-AGRO')
    
    def send_sms(self, mobile: str, message: str) -> dict:
        """
        Send SMS to a single recipient
        
        Args:
            mobile: Phone number in format +254XXXXXXXXX
            message: SMS message content
            
        Returns:
            dict: API response with status
        """
        if not self.api_key:
            logger.error("MOBITECH_API_KEY not configured in settings")
            return {"success": False, "error": "SMS API key not configured"}
        
        # Ensure phone number has correct format
        mobile = self._format_phone_number(mobile)
        
        headers = {
            "h_api_key": self.api_key,
            "Content-Type": "application/json"
        }
        
        payload = {
            "mobile": mobile,
            "response_type": "json",
            "sender_name": self.sender_name,
            "service_id": 0,
            "message": message
        }
        
        try:
            response = requests.post(
                self.API_URL,
                json=payload,
                headers=headers,
                timeout=15
            )
            response.raise_for_status()
            result = response.json()
            logger.info(f"SMS sent successfully to {mobile}")
            return {"success": True, "data": result}
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to send SMS to {mobile}: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def send_bulk_sms(self, recipients: list, message: str) -> dict:
        """
        Send SMS to multiple recipients
        
        Args:
            recipients: List of phone numbers
            message: SMS message content
            
        Returns:
            dict: Results for each recipient
        """
        results = {
            "total": len(recipients),
            "successful": 0,
            "failed": 0,
            "details": []
        }
        
        for mobile in recipients:
            result = self.send_sms(mobile, message)
            if result.get("success"):
                results["successful"] += 1
            else:
                results["failed"] += 1
            results["details"].append({
                "mobile": mobile,
                **result
            })
        
        return results
    
    def _format_phone_number(self, phone: str) -> str:
        """Format phone number to +254 format"""
        phone = phone.strip().replace(" ", "").replace("-", "")
        
        if phone.startswith("0"):
            phone = "+254" + phone[1:]
        elif phone.startswith("254"):
            phone = "+" + phone
        elif not phone.startswith("+"):
            phone = "+254" + phone
            
        return phone


class ClimateAlertSMS:
    """Climate-specific SMS alert templates and sending"""
    
    def __init__(self):
        self.sms_service = SMSService()
    
    def send_drought_alert(self, mobile: str, rainfall_deficit: float, region: str) -> dict:
        """Send drought warning SMS"""
        message = (
            f"🌾 LIMA Climate Alert\n\n"
            f"⚠️ DRY SPELL WARNING\n"
            f"Region: {region}\n"
            f"Rainfall deficit: {abs(rainfall_deficit):.0f}%\n\n"
            f"Recommendation: Consider delayed planting or drought-resistant varieties.\n\n"
            f"Stay informed at lima-agro.com"
        )
        return self.sms_service.send_sms(mobile, message)
    
    def send_ndvi_alert(self, mobile: str, ndvi_value: float, region: str) -> dict:
        """Send vegetation stress alert SMS"""
        message = (
            f"🌾 LIMA Climate Alert\n\n"
            f"🌱 VEGETATION STRESS DETECTED\n"
            f"Region: {region}\n"
            f"NDVI Index: {ndvi_value:.2f}\n\n"
            f"Recommendation: Consider irrigation or nutrient supplementation.\n\n"
            f"Stay informed at lima-agro.com"
        )
        return self.sms_service.send_sms(mobile, message)
    
    def send_insurance_trigger_alert(self, mobile: str, trigger_type: str, current_value: str, threshold: str) -> dict:
        """Send insurance threshold alert SMS"""
        message = (
            f"🌾 LIMA Insurance Alert\n\n"
            f"📊 THRESHOLD TRIGGERED\n"
            f"Index: {trigger_type}\n"
            f"Current: {current_value}\n"
            f"Threshold: {threshold}\n\n"
            f"Potential payout may apply. Check your dashboard for details.\n\n"
            f"lima-agro.com"
        )
        return self.sms_service.send_sms(mobile, message)
    
    def send_planting_advisory(self, mobile: str, crop: str, window: str, region: str) -> dict:
        """Send optimal planting window SMS"""
        message = (
            f"🌾 LIMA Planting Advisory\n\n"
            f"🗓️ OPTIMAL PLANTING WINDOW\n"
            f"Crop: {crop}\n"
            f"Region: {region}\n"
            f"Best window: {window}\n\n"
            f"Based on climate forecast analysis.\n\n"
            f"lima-agro.com"
        )
        return self.sms_service.send_sms(mobile, message)
    
    def send_custom_alert(self, mobile: str, title: str, message_body: str) -> dict:
        """Send custom climate alert SMS"""
        message = (
            f"🌾 LIMA Alert\n\n"
            f"{title}\n\n"
            f"{message_body}\n\n"
            f"lima-agro.com"
        )
        return self.sms_service.send_sms(mobile, message)
