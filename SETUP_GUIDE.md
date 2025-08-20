# SkinCare Pro Advisor - Setup & Execution Guide

## 🚀 Quick Start

### 1. Environment Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Set up OpenAI API key
# Edit backend_variables.env and add your OpenAI API key:
OPENAI_API_KEY="your-api-key-here"
```

### 2. Verify Project Structure

Your project should have:
```
├── execute_project.py          # Main execution script
├── web_interface.py           # Web interface
├── requirements.txt           # Dependencies
├── backend_variables.env      # API configuration
├── chatgpt_recommendations.csv # Product recommendations
├── keras_models/             # Pre-trained models
├── skin_dataset/             # Training/testing data
└── plots/                    # Training visualizations
```

### 3. Run the Project

#### Option A: Command Line Interface
```bash
python execute_project.py
```

#### Option B: Web Interface
```bash
python web_interface.py
# Then open http://localhost:5000 in your browser
```

## 📊 Model Performance Summary

| Model | Accuracy | Best For |
|-------|----------|----------|
| MobileNetV2 | 94% | **Recommended** - Best overall performance |
| VGG16 | 70% | Good alternative |
| EfficientNetB0 | 43% | Lower accuracy |
| ResNet50 | 32% | Lowest accuracy |

## 🔧 Customization

### Adding New Images for Testing
1. Place your images in the `skin_dataset/test/` folder
2. Organize by skin type: `acne/`, `dry/`, `oil/`
3. Run the analysis

### Updating Recommendations
1. Edit `chatgpt_recommendations.csv`
2. Add new products with format: `Skin Type,Recommendation,Product,Website`

### Using Different Models
1. Change the model path in `execute_project.py`:
   ```python
   self.model_path = "keras_models/vgg16_skin_classification_model.keras"
   ```

## 🎯 Usage Examples

### 1. Single Image Analysis
```python
from execute_project import SkinCareAnalyzer

analyzer = SkinCareAnalyzer()
result = analyzer.analyze_image("path/to/your/image.jpg")
```

### 2. Batch Processing
```python
import os
analyzer = SkinCareAnalyzer()

for image_file in os.listdir("test_images/"):
    if image_file.endswith(('.jpg', '.jpeg', '.png')):
        analyzer.analyze_image(f"test_images/{image_file}")
```

## 🛠️ Troubleshooting

### Common Issues

1. **Model Not Found**
   - Ensure model files are in `keras_models/` directory
   - Check file paths in the scripts

2. **OpenAI API Issues**
   - Verify API key in `backend_variables.env`
   - Check internet connection
   - Ensure API key has sufficient credits

3. **Image Loading Errors**
   - Ensure images are valid JPG/JPEG/PNG files
   - Check file permissions

4. **Memory Issues**
   - Reduce batch size in training scripts
   - Use smaller image sizes

## 📈 Training New Models

If you want to retrain models:

```bash
# Run any training notebook
jupyter notebook training_model_ipynb/skin_classify_MobileNetV2.ipynb

# Or use the plotting notebook for analysis
jupyter notebook plotting_models.ipynb
```

## 🔐 Security Notes

- Never commit your OpenAI API key to version control
- Use environment variables for sensitive data
- Consider rate limiting for production use

## 📞 Support

For issues:
1. Check this guide first
2. Verify all dependencies are installed
3. Check file paths and permissions
4. Review error messages carefully
