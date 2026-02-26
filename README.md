# 🎬 AI Storyboard Generator

A professional AI-powered tool that transforms stories into detailed storyboards with scene segmentation, emotion detection, and cinematic shot suggestions.

## ✨ Features

### 🎯 Core Functionality
- **AI-Powered Scene Segmentation** - Automatically breaks stories into professional scenes
- **Emotion Detection** - Identifies emotions and moods in story content
- **Cinematic Shot Suggestions** - Recommends camera angles, movements, and lighting
- **Character Extraction** - Identifies and tracks characters throughout the story
- **Professional Formatting** - Industry-standard storyboard output

### 🌍 Multilingual Support
- **9+ Languages Supported**: English, Hindi, Spanish, French, German, Chinese, Arabic, Tamil, Telugu
- **Automatic Language Detection** - Smart detection of input language
- **Native Language Processing** - Scene analysis in detected language
- **Cultural Context Awareness** - Emotion detection with cultural nuances

### 💾 Data Management
- **File-Based Storage** - Stories saved as individual JSON files
- **Story History** - View and manage all generated storyboards
- **Export Options** - Download individual scenes or complete storyboards
- **Print Support** - Professional print-ready formatting

### 🎨 Professional UI
- **Modern Design** - Clean, intuitive interface
- **Responsive Layout** - Works on desktop and mobile
- **Real-time Feedback** - Loading states and success notifications
- **Professional Typography** - Industry-standard fonts and styling

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Flask framework
- Modern web browser

### Installation

1. **Clone or download the project**
   ```bash
   cd "AI Storyboard Generator"
   ```

2. **Install dependencies**
   ```bash
   pip install flask
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open in browser**
   Navigate to `http://localhost:5000`

## 📖 Usage Guide

### 1. Create a Storyboard
1. Enter your story in the text area
2. Click "Generate Storyboard"
3. AI automatically processes and creates scenes

### 2. Review Results
- **Scene Cards** - Each scene with camera angles and mood
- **Copy/Export** - Individual scene actions
- **Print/Export All** - Complete storyboard options

### 3. Manage Stories
- **Story History** - View all generated storyboards
- **Download** - Export as JSON files
- **Delete** - Remove unwanted stories

## 🏗️ Project Structure

```
AI Storyboard Generator/
├── app.py                 # Main Flask application
├── storyboard.py          # Core storyboard generation logic
├── ai_processor.py        # AI processing engine
├── language_processor.py  # Multilingual support
├── image_generator.py     # AI image generation
├── file_manager.py        # File storage management
├── templates/             # HTML templates
│   ├── index.html         # Main interface
│   ├── history.html       # Story history page
│   └── view_story.html    # Individual story view
├── static/                # Static assets
│   └── style.css          # Professional styling
├── stories/               # Generated story files (JSON)
└── README.md             # This file
```

## 🧠 AI Processing Pipeline

### 1. Language Detection
```python
# Automatic language identification
language = language_processor.detect_language(story_text)
```

### 2. Scene Segmentation
```python
# AI-powered scene breakdown
scenes = ai_processor.segment_scenes_ai(story_text, target_scenes, language)
```

### 3. Scene Analysis
```python
# Comprehensive scene processing
analysis = ai_processor.process_scene(scene_description, scene_number, language)
```

### 4. Output Generation
```python
# Professional storyboard format
storyboard = generate_storyboard(story_text, scene_count, language)
```

## 🎭 Supported Languages

| Language | Code | Native Script | Auto-Detection |
|----------|------|---------------|----------------|
| English | `english` | Latin | ✅ |
| Hindi | `hindi` | देवनागरी | ✅ |
| Spanish | `spanish` | Latin | ✅ |
| French | `french` | Latin | ✅ |
| German | `german` | Latin | ✅ |
| Chinese | `chinese` | 汉字 | ✅ |
| Arabic | `arabic` | العربية | ✅ |
| Tamil | `tamil` | தமிழ் | ✅ |
| Telugu | `telugu` | తెలుగు | ✅ |

## 📊 Scene Analysis Features

### 🎥 Cinematic Elements
- **Camera Angles**: Wide Shot, Close-Up, Over-the-Shoulder, Medium Shot
- **Camera Movements**: Pan, Tilt, Dolly, Zoom, Crane
- **Lighting**: Natural, Dramatic, Soft, Hard, Backlit
- **Shot Types**: Establishing, Detail, Reaction, POV

### 😊 Emotion Detection
- **Primary Emotions**: Happy, Sad, Angry, Fear, Surprise, Disgust
- **Secondary Emotions**: Excitement, Anxiety, Hope, Despair
- **Mood Analysis**: Mysterious, Romantic, Tense, Playful
- **Cultural Context**: Language-specific emotional expressions

### 👥 Character Analysis
- **Character Identification**: Name extraction and tracking
- **Character Relationships**: Interaction patterns
- **Character Arcs**: Development throughout scenes
- **Dialogue Attribution**: Speaker identification

## 🔧 Technical Details

### AI Processing Architecture
```
Input Story → Language Detection → Scene Segmentation → Character/Emotion Analysis → Shot Suggestions → Output Generation
```

### File Storage Format
```json
{
  "id": "unique_story_id",
  "title": "Story Title",
  "original_text": "Original story content",
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:00:00",
  "scenes": [
    {
      "scene": 1,
      "description": "Scene description",
      "camera": "Camera angle",
      "movement": "Camera movement",
      "lighting": "Lighting style",
      "mood": "Scene mood",
      "emotions": ["emotion1", "emotion2"],
      "characters": ["character1", "character2"],
      "rationale": "Shot rationale",
      "language": "detected_language",
      "narration": "Scene narration"
    }
  ]
}
```

### API Endpoints
- `GET /` - Main interface
- `POST /` - Generate storyboard
- `GET /history` - Story history
- `GET /story/<id>` - View specific story
- `GET /download_story/<id>` - Download story JSON
- `POST /delete_story/<id>` - Delete story
- `GET /api/stories` - API: All stories
- `GET /api/story/<id>` - API: Specific story

## 🎨 Customization

### Adding New Languages
1. Update `language_processor.py`:
   ```python
   # Add language patterns
   LANGUAGE_PATTERNS = {
       'new_language': {
           'sentence_endings': ['.', '。'],
           'transition_words': ['and', 'then'],
           'emotions': {...}
       }
   }
   ```

2. Update HTML language options
3. Add narration templates

### Customizing Shot Suggestions
```python
# In ai_processor.py
SHOT_SUGGESTIONS = {
    'emotion_shot_mapping': {
        'happy': ['Wide Shot', 'Medium Shot'],
        'tense': ['Close-Up', 'Over-the-Shoulder']
    }
}
```

### Styling Customization
- Modify `static/style.css` for visual changes
- Update color variables in `:root` section
- Adjust responsive breakpoints

## 🔒 Security & Privacy

- **Local Processing**: All AI processing happens locally
- **No External APIs**: No data sent to external services
- **File Storage**: Stories stored locally as JSON files
- **No Tracking**: No analytics or user tracking

## 🐛 Troubleshooting

### Common Issues

1. **Stories not saving**
   - Check `stories/` directory permissions
   - Ensure disk space is available

2. **Language detection not working**
   - Verify text contains recognizable patterns
   - Check language processor configuration

3. **Scene generation errors**
   - Ensure story text is not empty
   - Check for special characters in input

### Debug Mode
```bash
# Run with debug output
python app.py
```

### Log Files
Check console output for error messages and debugging information.

## 🚀 Future Enhancements

### Planned Features
- [ ] **AI Image Generation** - Real storyboard images
- [ ] **PDF Export** - Professional PDF storyboards
- [ ] **Collaboration** - Multi-user editing
- [ ] **Cloud Storage** - Online story management
- [ ] **Advanced Analytics** - Story insights
- [ ] **Voice Input** - Dictation support
- [ ] **Real-time Preview** - Live scene updates

### Integration Possibilities
- **Video Editing Software** - Import to editing tools
- **Screenwriting Software** - Integration with writing tools
- **Production Management** - Connect to production workflows
- **Cloud Services** - Sync with cloud storage

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For questions, issues, or suggestions:
- Check the troubleshooting section
- Review the code documentation
- Test with different story inputs
- Verify file permissions

---

**🎬 Transform your stories into professional storyboards with AI-powered precision!**
