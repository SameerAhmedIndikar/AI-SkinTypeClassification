#!/usr/bin/env python3
"""
Web Interface for SkinCare Pro Advisor
A simple Flask web interface for skin type analysis
"""

import os
import sys
from flask import Flask, request, render_template, jsonify
import base64
from io import BytesIO
from PIL import Image
import numpy as np

# Import our analyzer
from execute_project import SkinCareAnalyzer

app = Flask(__name__)
analyzer = SkinCareAnalyzer()

@app.route('/')
def home():
    """Home page"""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>SkinCare Pro Advisor</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
            .upload-area { border: 2px dashed #ccc; padding: 40px; text-align: center; margin: 20px 0; }
            .upload-area:hover { border-color: #007bff; }
            .result { margin: 20px 0; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }
            .recommendation { margin: 10px 0; padding: 10px; background: #f8f9fa; border-radius: 5px; }
            .confidence { font-size: 1.2em; color: #007bff; }
            .skin-type { font-size: 1.5em; font-weight: bold; color: #28a745; }
        </style>
    </head>
    <body>
        <h1>🌟 SkinCare Pro Advisor</h1>
        <p>Upload a photo of your skin to get personalized skincare recommendations!</p>
        
        <div class="upload-area">
            <form action="/analyze" method="post" enctype="multipart/form-data">
                <input type="file" name="image" accept="image/*" required>
                <br><br>
                <button type="submit">Analyze Skin</button>
            </form>
        </div>
        
        <div id="results"></div>
    </body>
    </html>
    '''

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze uploaded image"""
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    try:
        # Save uploaded file temporarily
        temp_path = "temp_upload.jpg"
        file.save(temp_path)
        
        # Analyze image
        result = analyzer.analyze_image(temp_path)
        
        # Clean up
        if os.path.exists(temp_path):
            os.remove(temp_path)
        
        if result:
            return render_template_string('''
            <!DOCTYPE html>
            <html>
            <head>
                <title>Analysis Results</title>
                <style>
                    body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
                    .result { margin: 20px 0; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }
                    .recommendation { margin: 10px 0; padding: 10px; background: #f8f9fa; border-radius: 5px; }
                    .confidence { font-size: 1.2em; color: #007bff; }
                    .skin-type { font-size: 1.5em; font-weight: bold; color: #28a745; }
                    .back-btn { margin: 20px 0; }
                </style>
            </head>
            <body>
                <h1>🌟 Analysis Results</h1>
                
                <div class="result">
                    <h2>Skin Type Analysis</h2>
                    <p class="skin-type">Detected: {{ prediction.class.upper() }}</p>
                    <p class="confidence">Confidence: {{ "%.1f"|format(prediction.confidence * 100) }}%</p>
                </div>
                
                <div class="result">
                    <h2>💡 Personalized Recommendations</h2>
                    {% for rec in recommendations %}
                    <div class="recommendation">
                        <strong>{{ rec.Product }}</strong> - {{ rec.Recommendation }}
                        <br><small>Available at: {{ rec.Website }}</small>
                    </div>
                    {% endfor %}
                </div>
                
                <div class="back-btn">
                    <a href="/">← Analyze Another Image</a>
                </div>
            </body>
            </html>
            ''', **result)
        else:
            return jsonify({'error': 'Analysis failed'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def render_template_string(template, **kwargs):
    """Simple template rendering"""
    from jinja2 import Template
    return Template(template).render(**kwargs)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
