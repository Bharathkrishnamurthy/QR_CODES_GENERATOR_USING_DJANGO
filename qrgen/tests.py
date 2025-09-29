from django.test import TestCase
from django.urls import reverse

class QRCodeViewTests(TestCase):
    def test_generate_qr_code_with_text(self):
        response = self.client.post(reverse('generate_qr_code'), {
            'data': 'Hello, world!'
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        self.assertIn('file_url', response.json())
