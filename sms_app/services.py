import os
import requests
from dotenv import load_dotenv
from django.conf import settings

load_dotenv(settings.BASE_DIR / '.env')


def send_sms(recipient, message):
    api_token = os.getenv('IPROG_API_TOKEN', '').strip()

    if not api_token or api_token == 'your_api_token_here':
        return False, 'SMS API token is not configured.'

    url = 'https://www.iprogsms.com/api/v1/sms_messages'

    payload = {
        'api_token': api_token,
        'phone_number': recipient.lstrip('+'),
        'message': message
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=30
        )

        result = response.json()

        if response.ok and str(result.get('status')) == '200':
            return True, 'SMS successfully submitted for delivery.'

        return False, (
            'SMS rejected. Check your API token, '
            'SMS credits, recipient network, and message content.'
        )

    except requests.exceptions.Timeout:
        return False, 'Request timed out. Check your IPROG dashboard before retrying.'

    except requests.exceptions.ConnectionError:
        return False, 'Unable to connect to the SMS provider.'

    except requests.exceptions.RequestException:
        return False, 'An SMS provider connection error occurred.'

    except ValueError:
        return False, 'Invalid response from the SMS provider.'