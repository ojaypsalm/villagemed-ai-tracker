# VillageMed AI Symptom Tracker

> An AI-powered early prototype for facial-based health screening using computer vision to detect signs of fatigue, stress, and estimate vital signs during medical triage.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8.1-green.svg)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.8-orange.svg)](https://google.github.io/mediapipe/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📖 Overview

VillageMed is a research prototype developed as part of the Otondo Team by DSHub initiative to explore the feasibility of using smartphone/webcam cameras for preliminary health screening. The system leverages facial landmark detection and computer vision algorithms to:

- 🎯 Track 468 facial landmarks in real-time using MediaPipe
- 😊 Detect basic emotional states (happy, neutral, stressed)
- 👁️ Analyze eye concentration levels and facial fatigue indicators
- 💓 Estimate vital signs (temperature, heart rate, respiratory rate) based on facial features
- 📊 Log detection data for analysis and review
- ⚡ Achieve real-time performance (≥10 FPS) on standard hardware

## ⚠️ Important Disclaimer

**This is a research prototype and NOT a medical device.** The vital sign estimations are algorithmic approximations for demonstration and research purposes only. This system should NEVER be used for actual medical diagnosis, treatment decisions, or replace qualified healthcare professionals and proper medical equipment.

## ✨ Key Features

### Real-Time Facial Analysis
- **468-Point Landmark Tracking**: Full facial mesh detection using Google's MediaPipe
- **Eye Aspect Ratio (EAR) Calculation**: Measures eye openness for fatigue detection
- **Mouth Aspect Ratio (MAR) Calculation**: Analyzes mouth shape for expression recognition
- **FPS Monitoring**: Color-coded performance indicator (Green ≥10, Yellow ≥5, Red <5)

### Emotion Detection
Classifies facial expressions into three categories:
- **Happy**: Open eyes + smiling mouth
- **Neutral**: Normal resting face
- **Stressed**: Tired eyes or tense facial features

### Vital Signs Estimation
Estimates the following metrics based on facial feature concentration:
- **Temperature** (°C): Base 36.5°C with stress-adjusted offset
- **Heart Rate** (bpm): 50-120 range, modified by stress and concentration factors
- **Respiratory Rate** (bpm): 12-25 range, adjusted for emotional state
- **Concentration Level**: 0-1 scale based on eye openness and alertness

### Data Logging & Export
- Automatic timestamped session logging
- JSON export for analysis
- Screenshot capture functionality
- Session summary statistics

## 🛠️ Technology Stack

- **Python 3.8+**: Core programming language
- **OpenCV 4.8.1**: Computer vision and video processing
- **MediaPipe 0.10.8**: Facial landmark detection
- **NumPy 1.24.3**: Numerical computations

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- Webcam or smartphone camera
- Windows, macOS, or Linux

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/ojaypsalm/villagemed-ai-tracker.git
cd villagemed-ai-tracker
```

2. **Create virtual environment (recommended)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Run the application
```bash
python villagemed_tracker.py
```

### Keyboard Controls
- **`s`** - Save screenshot of current frame
- **`r`** - Reset session logs
- **`q`** - Quit application

### Expected Output
The application displays a real-time video window showing:
- Live facial landmark overlay (468 points)
- Current FPS (frames per second)
- Detected emotion state
- Estimated vital signs
- Concentration level

## 📊 Project Deliverables


1. ✅ **Environment Setup**: Documented dependencies with versions
2. ✅ **FaceMesh Detection**:468 landmark tracking with screenshots
3. ✅ **FPS Counter**: Real-time performance monitoring (target ≥10 FPS)
4. ✅ **Expression Logging**: Emotion detection and vital signs estimation
5. ✅ **Demo Video**: 1-minute demonstration (MP4 format)
6. ✅ **Code Documentation**: Comprehensive docstrings and MIT license
7. ✅ **Ethics Reflection**: Analysis of bias challenges in health AI

## 🔬 Technical Approach

### Emotion Detection Algorithm
```
IF EAR > 0.25 AND MAR > 0.35:
    emotion = "happy"
ELSE IF EAR < 0.22:
    emotion = "stressed"
ELSE:
    emotion = "neutral"
```

### Vital Signs Calculation
- **Concentration Level**: Normalized EAR (0-1 scale)
- **Temperature**: `base_temp + stress_offset + noise`
- **Heart Rate**: `base_hr × stress_factor × concentration_factor`
- **Respiratory Rate**: `base_rr × stress_factor`

*Note: These are algorithmic estimates, not actual physiological measurements*

## 📁 Project Structure

```
villagemed-ai-tracker/
├── villagemed_tracker.py       # Main application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── ethics_reflection.md        # Bias and ethics analysis
```

## 🧪 Performance Metrics

- **Target FPS**: ≥10 FPS
- **Achieved FPS**: 12-15 FPS (standard laptop with webcam)
- **Detection Confidence**: 50% minimum (MediaPipe setting)
- **Tracking Confidence**: 50% minimum (MediaPipe setting)

## 🤔 Ethical Considerations

This prototype addresses critical bias challenges in health AI:

### Identified Risks
- **Skin Tone Bias**: Facial detection may perform poorly on darker skin tones
- **Gender Bias**: Emotion algorithms may misclassify based on stereotypical training data
- **Age Bias**: Elderly and pediatric patients underrepresented in training datasets
- **Cultural Bias**: Eye contact norms vary across cultures
- **Neurodiversity**: Atypical gaze patterns not accounted for

### Mitigation Strategies
- Diverse, representative training datasets
- Continuous bias auditing across demographics
- Transparent communication of limitations
- Informed consent protocols
- Community involvement in development

See [`ethics_reflection.md`](ethics_reflection.md) for detailed analysis.

## 🐛 Troubleshooting

### Camera Not Found
```python
# Try different camera IDs
tracker = VillageMedTracker(camera_id=1)  # or 2, 3, etc.
```

### Low FPS Performance
- Close resource-intensive applications
- Ensure adequate lighting
- Update graphics drivers
- Reduce video resolution in code

### No Face Detected
- Improve lighting conditions
- Face camera directly
- Check camera permissions
- Ensure face is within frame

## 📈 Future Enhancements

- [ ] Expand emotion categories beyond 3 basic states
- [ ] Multi-face detection and tracking
- [ ] Integration with actual medical sensors
- [ ] Mobile app deployment (iOS/Android)
- [ ] Cloud-based data analytics dashboard
- [ ] Comprehensive bias testing framework
- [ ] HIPAA compliance for medical use
- [ ] Multi-language support

## 👥 Contributors

**Otondo Team by DSHub**
- Developer: ojo samuel ([@ojaypsalm](https://github.com/ojaypsalm))

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Google MediaPipe team for facial landmark detection framework
- OpenCV community for computer vision tools
- DSHub Otondo Team for project guidance and support

## 📚 References

- [MediaPipe Face Mesh Documentation](https://google.github.io/mediapipe/solutions/face_mesh.html)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Eye Aspect Ratio for Drowsiness Detection](https://vision.fe.uni-lj.si/cvww2016/proceedings/papers/05.pdf)

---

**⭐ If you found this project useful, please consider giving it a star!**

*Last Updated: October 4, 2025*
