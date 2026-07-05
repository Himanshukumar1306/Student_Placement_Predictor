import unittest
import json
import os
import pandas as pd
import numpy as np
from app import app, load_model

class FlaskAppTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Ensure model is trained and available before running tests
        if not os.path.exists('model.pkl'):
            print("Model not found, generating dataset and training model...")
            from generate_dataset import generate_data
            from train import train_model
            generate_data(num_samples=100)
            train_model()
        
        cls.app = app
        cls.client = cls.app.test_client()
        cls.app.config['TESTING'] = True
        
        # Load model explicitly in test environment
        load_model()

    def test_home_page(self):
        """Test that home page loads successfully"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Student Placement Predictor', response.data)

    def test_predict_success(self):
        """Test prediction endpoint with valid parameters"""
        payload = {
            'cgpa': 9.2,
            'communication_skills': 8.5,
            'resume_rating': 8.0,
            'coding_score': 9.5,
            'placement_attendance': 95.0
        }
        response = self.client.post(
            '/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertIn('placed', data)
        self.assertIn('probability', data)
        self.assertIn(data['placed'], [0, 1])

    def test_predict_invalid_cgpa(self):
        """Test that invalid CGPA range returns 400 Bad Request"""
        payload = {
            'cgpa': 12.0,  # Invalid (> 10)
            'communication_skills': 8.0,
            'resume_rating': 7.5,
            'coding_score': 9.0,
            'placement_attendance': 85.0
        }
        response = self.client.post(
            '/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertFalse(data['success'])
        self.assertIn('error', data)

    def test_predict_missing_fields(self):
        """Test that missing fields returns 400 Bad Request"""
        payload = {
            'cgpa': 8.5,
            'communication_skills': 8.0
            # missing other fields
        }
        response = self.client.post(
            '/predict',
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertFalse(data['success'])

if __name__ == '__main__':
    unittest.main()
