import random
import re
from ai_processor import AIProcessor

# Initialize AI processor
ai_processor = AIProcessor()

# Legacy variables for compatibility
camera_angles = [
    "Wide Shot",
    "Close-Up", 
    "Over-the-Shoulder Shot",
    "Medium Shot"
]

moods = [
    "Mysterious",
    "Dark",
    "Emotional",
    "Suspenseful",
    "Happy"
]

def expand_story_to_scenes(text, target_scenes, language=None):
    """Expand a story to have exactly target_scenes scenes with perfect coherence"""
    # Use AI processor for scene segmentation
    return ai_processor.segment_scenes_ai(text, target_scenes, language)

def generate_storyboard(text, scene_count=None, language=None):
    """Generate storyboard with AI-powered analysis"""
    # Determine number of scenes
    if scene_count and scene_count > 0:
        target_scenes = min(scene_count, 20)  # Cap at 20 scenes
        scene_descriptions = expand_story_to_scenes(text, target_scenes, language)
    else:
        # Use AI segmentation for auto-detection
        scene_descriptions = ai_processor.segment_scenes_ai(text, None, language)
    
    storyboard = []
    
    for i, description in enumerate(scene_descriptions):
        if description.strip():
            # Process scene with AI
            scene_analysis = ai_processor.process_scene(description, i + 1, language)
            
            storyboard.append({
                "scene": i + 1,
                "description": description.strip(),
                "camera": scene_analysis['shot_suggestion']['shot'],
                "movement": scene_analysis['shot_suggestion']['movement'],
                "lighting": scene_analysis['shot_suggestion']['lighting'],
                "mood": scene_analysis['mood'],
                "emotions": scene_analysis['emotions'],
                "characters": scene_analysis['characters'],
                "rationale": scene_analysis['shot_suggestion']['rationale'],
                "language": scene_analysis['language'],
                "narration": scene_analysis['narration']
            })

    return storyboard