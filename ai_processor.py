import re
import random
from typing import List, Dict, Tuple
from language_processor import LanguageProcessor

class AIProcessor:
    """Advanced AI processing for scene segmentation, character detection, and emotion analysis"""
    
    def __init__(self):
        # Initialize language processor
        self.language_processor = LanguageProcessor()
        
        # Enhanced emotion keywords (English as fallback)
        self.emotion_keywords = {
            'happy': ['smiled', 'laughed', 'joy', 'excited', 'cheerful', 'delighted', 'glad', 'pleased', 'content', 'elated'],
            'sad': ['cried', 'tears', 'sorrow', 'grief', 'melancholy', 'depressed', 'heartbroken', 'mournful', 'somber'],
            'angry': ['furious', 'rage', 'mad', 'angry', 'irritated', 'frustrated', 'annoyed', 'outraged', 'resentful'],
            'fear': ['scared', 'afraid', 'terrified', 'frightened', 'panic', 'anxious', 'worried', 'nervous', 'dread'],
            'surprise': ['shocked', 'amazed', 'astonished', 'surprised', 'stunned', 'bewildered', 'confused', 'startled'],
            'love': ['love', 'adore', 'cherish', 'affection', 'romantic', 'passionate', 'devoted', 'tender'],
            'mystery': ['mysterious', 'unknown', 'secret', 'hidden', 'enigmatic', 'puzzling', 'curious', 'intriguing'],
            'suspense': ['tension', 'suspense', 'anticipation', 'anxious', 'edge', 'nervous', 'worried', 'unsettled']
        }
        
        # Character indicators
        self.character_indicators = {
            'pronouns': ['he', 'she', 'they', 'him', 'her', 'them', 'his', 'hers', 'their'],
            'titles': ['mr', 'mrs', 'dr', 'sir', 'madam', 'captain', 'officer', 'detective', 'professor'],
            'relationships': ['father', 'mother', 'brother', 'sister', 'friend', 'enemy', 'lover', 'husband', 'wife']
        }
        
        # Scene transition words (English as fallback)
        self.scene_transitions = [
            'meanwhile', 'suddenly', 'then', 'next', 'after', 'later', 'meanwhile', 'however', 'but',
            'when', 'as', 'while', 'during', 'until', 'before', 'following', 'subsequently'
        ]
        
        # Enhanced cinematic shots
        self.cinematic_shots = {
            'establishing': [
                'Wide Shot', 'Extreme Wide Shot', 'Aerial Shot', 'Establishing Shot',
                'Long Shot', 'Full Shot', 'Panorama'
            ],
            'medium': [
                'Medium Shot', 'Medium Close-Up', 'Two Shot', 'Over-the-Shoulder Shot',
                'Point of View Shot', 'Profile Shot'
            ],
            'close': [
                'Close-Up', 'Extreme Close-Up', 'Insert Shot', 'Detail Shot',
                'Tight Close-Up', 'Macro Shot'
            ],
            'dynamic': [
                'Tracking Shot', 'Dolly Shot', 'Crane Shot', 'Handheld Shot',
                'Steadicam Shot', 'Drone Shot', 'Zoom Shot'
            ]
        }
        
        # Camera movements
        self.camera_movements = [
            'pan left', 'pan right', 'tilt up', 'tilt down', 'dolly in', 'dolly out',
            'track left', 'track right', 'crane up', 'crane down', 'zoom in', 'zoom out'
        ]
    
    def detect_language(self, text: str) -> str:
        """Detect the language of input text"""
        return self.language_processor.detect_language(text)
    
    def detect_emotions(self, text: str, language: str = None) -> List[str]:
        """Detect emotions in text using multilingual analysis"""
        if not language:
            language = self.detect_language(text)
        
        # Use language processor for multilingual emotion detection
        return self.language_processor.detect_emotions_multilingual(text, language)
    
    def extract_characters(self, text: str, language: str = None) -> List[str]:
        """Extract character names from text"""
        if not language:
            language = self.detect_language(text)
        
        # For non-English languages, use different character extraction
        if language in ['hindi', 'arabic', 'chinese', 'tamil', 'telugu']:
            return self._extract_characters_multilingual(text, language)
        
        # English character extraction
        characters = []
        words = text.split()
        
        for i, word in enumerate(words):
            if word.istitle() and len(word) > 2:
                if word.lower() not in ['the', 'and', 'but', 'for', 'with', 'from', 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'between', 'among', 'during', 'without', 'within', 'upon', 'over', 'under']:
                    characters.append(word)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_characters = []
        for char in characters:
            if char not in seen:
                seen.add(char)
                unique_characters.append(char)
        
        return unique_characters[:5]
    
    def _extract_characters_multilingual(self, text: str, language: str) -> List[str]:
        """Extract characters for non-English languages"""
        # This is a simplified version - in production, you'd use language-specific NLP
        characters = []
        
        # For languages with different character patterns, use regex
        if language == 'hindi':
            # Find capitalized words in Hindi (simplified)
            hindi_words = re.findall(r'[\u0900-\u097F]+', text)
            for word in hindi_words:
                if len(word) > 2 and word not in characters:
                    characters.append(word)
        elif language == 'tamil':
            # Find Tamil words
            tamil_words = re.findall(r'[\u0B80-\u0BFF]+', text)
            for word in tamil_words:
                if len(word) > 2 and word not in characters:
                    characters.append(word)
        elif language == 'telugu':
            # Find Telugu words
            telugu_words = re.findall(r'[\u0C00-\u0C7F]+', text)
            for word in telugu_words:
                if len(word) > 2 and word not in characters:
                    characters.append(word)
        else:
            # For other languages, split and filter
            words = text.split()
            for word in words:
                if len(word) > 2 and word not in characters:
                    characters.append(word)
        
        return characters[:5]
    
    def segment_scenes_ai(self, text: str, target_scenes: int = None, language: str = None) -> List[str]:
        """AI-powered scene segmentation with multilingual support"""
        if not language:
            language = self.detect_language(text)
        
        # Use language processor for scene segmentation
        return self.language_processor.segment_scenes_multilingual(text, target_scenes, language)
    
    def _adjust_scene_count(self, scenes: List[str], target: int) -> List[str]:
        """Adjust scene count to match target"""
        current_count = len(scenes)
        
        if current_count == target:
            return scenes
        elif current_count > target:
            # Combine scenes to reduce count
            return self._combine_scenes(scenes, target)
        else:
            # Split scenes to increase count
            return self._expand_scenes(scenes, target)
    
    def _combine_scenes(self, scenes: List[str], target: int) -> List[str]:
        """Combine scenes to reduce count"""
        while len(scenes) > target:
            # Find two shortest scenes to combine
            min_len = float('inf')
            combine_idx = 0
            
            for i in range(len(scenes) - 1):
                combined_len = len(scenes[i]) + len(scenes[i + 1])
                if combined_len < min_len:
                    min_len = combined_len
                    combine_idx = i
            
            # Combine two scenes
            scenes[combine_idx] = scenes[combine_idx] + ' ' + scenes[combine_idx + 1]
            scenes.pop(combine_idx + 1)
        
        return scenes
    
    def _expand_scenes(self, scenes: List[str], target: int) -> List[str]:
        """Expand scenes to increase count"""
        while len(scenes) < target:
            # Find longest scene to split
            max_len = 0
            split_idx = 0
            
            for i, scene in enumerate(scenes):
                if len(scene) > max_len:
                    max_len = len(scene)
                    split_idx = i
            
            # Split longest scene
            sentences = re.split(r'[.!?]+', scenes[split_idx])
            if len(sentences) > 1:
                mid = len(sentences) // 2
                first_half = '. '.join(sentences[:mid]) + '.'
                second_half = '. '.join(sentences[mid:]) + '.'
                
                scenes[split_idx] = first_half
                scenes.insert(split_idx + 1, second_half)
            else:
                # If can't split, add a variation
                original = scenes[split_idx]
                variation = f"The scene continues: {original.lower()}"
                scenes.insert(split_idx + 1, variation)
        
        return scenes
    
    def suggest_cinematic_shot(self, scene_text: str, emotions: List[str], characters: List[str]) -> Dict[str, str]:
        """Suggest cinematic shot based on scene content"""
        scene_lower = scene_text.lower()
        
        # Determine shot type based on content
        if any(word in scene_lower for word in ['establish', 'setting', 'location', 'city', 'forest', 'building']):
            shot_type = 'establishing'
        elif any(word in scene_lower for word in ['face', 'eyes', 'tears', 'smile', 'expression']):
            shot_type = 'close'
        elif any(word in scene_lower for word in ['conversation', 'talk', 'dialogue', 'together']):
            shot_type = 'medium'
        else:
            shot_type = 'dynamic'
        
        # Select shot
        shot = random.choice(self.cinematic_shots[shot_type])
        
        # Add camera movement
        movement = random.choice(self.camera_movements)
        
        # Add emotion-based lighting
        lighting = self._get_lighting_suggestion(emotions)
        
        return {
            'shot': shot,
            'movement': movement,
            'lighting': lighting,
            'rationale': self._get_shot_rationale(shot_type, emotions, characters)
        }
    
    def _get_lighting_suggestion(self, emotions: List[str]) -> str:
        """Get lighting suggestion based on emotions"""
        lighting_map = {
            'happy': 'Warm, bright lighting with golden hour feel',
            'sad': 'Soft, diffused lighting with blue undertones',
            'angry': 'High contrast, harsh lighting with deep shadows',
            'fear': 'Low key lighting with dramatic shadows',
            'surprise': 'Sudden lighting change or flash effect',
            'love': 'Soft, warm lighting with lens flare',
            'mystery': 'Chiaroscuro lighting with deep shadows',
            'suspense': 'Uneven lighting with moving shadows'
        }
        
        for emotion in emotions:
            if emotion in lighting_map:
                return lighting_map[emotion]
        
        return 'Natural, balanced lighting'
    
    def _get_shot_rationale(self, shot_type: str, emotions: List[str], characters: List[str]) -> str:
        """Get rationale for shot choice"""
        rationales = {
            'establishing': f"Establishes the setting and creates {emotions[0] if emotions else 'neutral'} atmosphere",
            'medium': f"Perfect for capturing character interactions and {emotions[0] if emotions else 'emotional'} reactions",
            'close': f"Intimate shot to emphasize {emotions[0] if emotions else 'emotional'} details and expressions",
            'dynamic': f"Creates visual energy and movement to enhance the {emotions[0] if emotions else 'dramatic'} tension"
        }
        
        return rationales.get(shot_type, "Optimal for visual storytelling")
    
    def process_scene(self, scene_text: str, scene_number: int, language: str = None) -> Dict:
        """Process a single scene with full AI analysis"""
        if not language:
            language = self.detect_language(scene_text)
        
        # Detect emotions
        emotions = self.detect_emotions(scene_text, language)
        
        # Extract characters
        characters = self.extract_characters(scene_text, language)
        
        # Suggest cinematic shot
        shot_suggestion = self.suggest_cinematic_shot(scene_text, emotions, characters)
        
        # Generate narration in the detected language
        narration = self.language_processor.format_scene_narration({
            'scene': scene_number,
            'description': scene_text,
            'camera': shot_suggestion['shot'],
            'movement': shot_suggestion['movement'],
            'lighting': shot_suggestion['lighting'],
            'mood': emotions[0] if emotions else 'neutral',
            'characters': characters,
            'emotions': emotions
        }, language)
        
        return {
            'scene_number': scene_number,
            'text': scene_text,
            'language': language,
            'emotions': emotions,
            'characters': characters,
            'shot_suggestion': shot_suggestion,
            'mood': emotions[0] if emotions else 'neutral',
            'narration': narration
        }
