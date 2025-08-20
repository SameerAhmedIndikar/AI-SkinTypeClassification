#!/usr/bin/env python3
"""
SkinCare Pro Advisor - Project Execution Script
This script provides a complete workflow for skin type classification and recommendations
"""

import os
import sys
import tensorflow as tf
import numpy as np
import pandas as pd
from PIL import Image
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

class SkinCareAnalyzer:
    def __init__(self):
        self.model_path = "keras_models/mobilenetv2_skin_classification_model.keras"
        self.recommendations_path = "chatgpt_recommendations.csv"
        self.class_names = ['acne', 'dry', 'oil']
        self.resize = 224
        
        # Load model
        self.model = self.load_model()
        self.recommendations = self.load_recommendations()
        
    def load_model(self):
        """Load the pre-trained MobileNetV2 model"""
        if not os.path.exists(self.model_path):
            print(f"Error: Model file not found at {self.model_path}")
            return None
        return tf.keras.models.load_model(self.model_path)
    
    def load_recommendations(self):
        """Load product recommendations from CSV"""
        if not os.path.exists(self.recommendations_path):
            print(f"Error: Recommendations file not found at {self.recommendations_path}")
            return None
        return pd.read_csv(self.recommendations_path)
    
    def predict_skin_type(self, image_path):
        """Predict skin type from image"""
        if not self.model:
            return None
            
        # Load and preprocess image
        img = load_img(image_path, target_size=(self.resize, self.resize))
        img_array = img_to_array(img)
        img_array = preprocess_input(img_array.reshape(1, self.resize, self.resize, 3))
        
        # Make prediction
        predictions = self.model.predict(img_array)
        predicted_class_index = np.argmax(predictions)
        predicted_class = self.class_names[predicted_class_index]
        confidence = predictions[0][predicted_class_index]
        
        return {
            'class': predicted_class,
            'confidence': float(confidence),
            'probabilities': {class_name: float(prob) for class_name, prob in zip(self.class_names, predictions[0])}
        }
    
    def get_recommendations(self, skin_type):
        """Get product recommendations for skin type"""
        if self.recommendations is None:
            return []
            
        filtered = self.recommendations[
            self.recommendations['Skin Type'].str.lower() == skin_type.lower()
        ]
        
        return filtered.to_dict('records')
    
    def analyze_image(self, image_path):
        """Complete analysis workflow"""
        print(f"\n🔍 Analyzing image: {image_path}")
        
        # Predict skin type
        prediction = self.predict_skin_type(image_path)
        if not prediction:
            return None
            
        print(f"✅ Predicted skin type: {prediction['class'].upper()}")
        print(f"📊 Confidence: {prediction['confidence']:.2%}")
        
        # Get recommendations
        recommendations = self.get_recommendations(prediction['class'])
        
        print(f"\n💡 Recommendations for {prediction['class']} skin:")
        for rec in recommendations:
            print(f"   • {rec['Product']} - {rec['Recommendation']} ({rec['Website']})")
        
        return {
            'prediction': prediction,
            'recommendations': recommendations
        }

def main():
    """Main execution function"""
    print("🌟 SkinCare Pro Advisor - AI Skin Analysis System")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = SkinCareAnalyzer()
    
    if not analyzer.model:
        print("❌ Failed to load model. Please check the model file path.")
        return
    
    # Test with sample images
    test_images = [
        "skin_dataset/test/acne/86_jpg.rf.2b7913996c3ad01cb07f999a4d6719c5.jpg",
        "skin_dataset/test/dry/dry90_jpg.rf.46a961bf41ff94625238eb66e30a23e6.jpg",
        "skin_dataset/test/oil/6btilV86QSUkv7xuTd6f35DafDrlae4L1658497365_jpg.rf.8f7bace98d26d637f4715db0a68167f8.jpg"
    ]
    
    # Check if test images exist
    available_images = [img for img in test_images if os.path.exists(img)]
    
    if not available_images:
        print("⚠️ No test images found. Please provide an image path.")
        image_path = input("Enter image path: ").strip()
        if os.path.exists(image_path):
            analyzer.analyze_image(image_path)
    else:
        print(f"\n📸 Testing with {len(available_images)} sample images...")
        for img_path in available_images:
            analyzer.analyze_image(img_path)
            print("-" * 50)

if __name__ == "__main__":
    main()
