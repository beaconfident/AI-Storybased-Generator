import os
import requests
import json
import hashlib
from typing import Dict, List
from PIL import Image, ImageDraw, ImageFont
import io
import base64

class ImageGenerator:
    """AI-powered storyboard image generation service"""
    
    def __init__(self):
        # Create images directory
        self.images_dir = "static/generated_images"
        os.makedirs(self.images_dir, exist_ok=True)
        
        # For demo purposes, we'll use local generation
        # In production, you'd integrate with DALL-E, Midjourney, or Stable Diffusion
        self.use_local_generation = True
        
        # Style presets for different moods
        self.style_presets = {
            'happy': {
                'colors': ['#FFD700', '#FFA500', '#FF6B6B', '#98FB98'],
                'style': 'bright, warm, cheerful lighting',
                'composition': 'eye-level, balanced composition'
            },
            'sad': {
                'colors': ['#4169E1', '#6495ED', '#708090', '#B0C4DE'],
                'style': 'soft, diffused lighting, blue tones',
                'composition': 'slightly low angle, melancholic'
            },
            'angry': {
                'colors': ['#DC143C', '#8B0000', '#FF4500', '#B22222'],
                'style': 'high contrast, dramatic shadows',
                'composition': 'dynamic angles, tension'
            },
            'fear': {
                'colors': ['#2F4F4F', '#483D8B', '#191970', '#000080'],
                'style': 'low key lighting, dramatic shadows',
                'composition': 'unstable angles, claustrophobic'
            },
            'mystery': {
                'colors': ['#483D8B', '#6A5ACD', '#7B68EE', '#9370DB'],
                'style': 'chiaroscuro, deep shadows',
                'composition': 'obscured elements, partial visibility'
            },
            'suspense': {
                'colors': ['#2F4F4F', '#556B2F', '#8B4513', '#A0522D'],
                'style': 'uneven lighting, moving shadows',
                'composition': 'off-center, tension-building'
            },
            'love': {
                'colors': ['#FF69B4', '#FF1493', '#C71585', '#DB7093'],
                'style': 'soft warm lighting, lens flare',
                'composition': 'intimate, close proximity'
            },
            'neutral': {
                'colors': ['#808080', '#A9A9A9', '#D3D3D3', '#F5F5F5'],
                'style': 'natural balanced lighting',
                'composition': 'stable, professional'
            }
        }
    
    def generate_prompt(self, scene_data: Dict) -> str:
        """Generate detailed AI image prompt from scene data"""
        description = scene_data['description']
        mood = scene_data.get('mood', 'neutral')
        shot_type = scene_data.get('camera', 'Medium Shot')
        characters = scene_data.get('characters', [])
        emotions = scene_data.get('emotions', [])
        lighting = scene_data.get('lighting', 'Natural lighting')
        
        # Build prompt
        prompt_parts = []
        
        # Main action/description
        prompt_parts.append(f"Storyboard scene: {description}")
        
        # Shot type
        prompt_parts.append(f"{shot_type}")
        
        # Characters
        if characters:
            prompt_parts.append(f"featuring {', '.join(characters)}")
        
        # Mood and style
        style_preset = self.style_presets.get(mood, self.style_presets['neutral'])
        prompt_parts.append(style_preset['style'])
        prompt_parts.append(style_preset['composition'])
        prompt_parts.append(lighting)
        
        # Emotions
        if emotions:
            prompt_parts.append(f"emotional tone: {', '.join(emotions)}")
        
        # Technical details
        prompt_parts.extend([
            "cinematic quality",
            "professional storyboard illustration",
            "detailed, high quality",
            "film industry standard",
            "16:9 aspect ratio"
        ])
        
        return ", ".join(prompt_parts)
    
    def generate_local_image(self, scene_data: Dict) -> str:
        """Generate a local placeholder image with scene information"""
        # Create image
        width, height = 1280, 720
        img = Image.new('RGB', (width, height), color='#2C3E50')
        draw = ImageDraw.Draw(img)
        
        # Get style preset
        mood = scene_data.get('mood', 'neutral')
        style_preset = self.style_presets.get(mood, self.style_presets['neutral'])
        
        # Create gradient background
        for y in range(height):
            progress = y / height
            r = int(44 + (255 - 44) * progress * 0.3)
            g = int(62 + (255 - 62) * progress * 0.3)
            b = int(80 + (255 - 80) * progress * 0.3)
            draw.line([(0, y), (width, y)], fill=(r, g, b))
        
        # Add scene number
        try:
            font_large = ImageFont.truetype("arial.ttf", 48)
            font_medium = ImageFont.truetype("arial.ttf", 24)
            font_small = ImageFont.truetype("arial.ttf", 18)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        # Scene number
        scene_text = f"Scene {scene_data['scene']}"
        draw.text((50, 50), scene_text, fill='white', font=font_large)
        
        # Description
        description = scene_data['description']
        if len(description) > 80:
            description = description[:77] + "..."
        draw.text((50, 120), description, fill='white', font=font_medium)
        
        # Technical details
        details_y = 200
        details = [
            f"Shot: {scene_data.get('camera', 'Medium Shot')}",
            f"Mood: {scene_data.get('mood', 'Neutral')}",
            f"Movement: {scene_data.get('movement', 'Static')}",
            f"Lighting: {scene_data.get('lighting', 'Natural')}"
        ]
        
        for detail in details:
            draw.text((50, details_y), detail, fill='#B0C4DE', font=font_small)
            details_y += 30
        
        # Characters
        if scene_data.get('characters'):
            chars_text = f"Characters: {', '.join(scene_data['characters'])}"
            draw.text((50, details_y + 20), chars_text, fill='#FFD700', font=font_small)
        
        # Emotions
        if scene_data.get('emotions'):
            emotions_text = f"Emotions: {', '.join(scene_data['emotions'])}"
            draw.text((50, details_y + 50), emotions_text, fill='#FF69B4', font=font_small)
        
        # Add mood-based color overlay
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        
        # Add subtle color tint based on mood
        if mood in style_preset:
            color = style_preset['colors'][0]
            # Convert hex to RGB
            color_rgb = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))
            overlay_draw.rectangle([0, 0, width, height], fill=(*color_rgb, 30))
        
        # Composite overlay
        img = Image.alpha_composite(img.convert('RGBA'), overlay)
        
        # Save image
        filename = f"scene_{scene_data['scene']}_{hashlib.md5(description.encode()).hexdigest()[:8]}.png"
        filepath = os.path.join(self.images_dir, filename)
        img.save(filepath, 'PNG')
        
        return filename
    
    def generate_ai_image(self, scene_data: Dict) -> str:
        """Generate AI image using external API (placeholder for integration)"""
        # This is where you'd integrate with:
        # - OpenAI DALL-E API
        # - Stability AI Stable Diffusion API
        # - Midjourney API
        # - Replicate API
        
        prompt = self.generate_prompt(scene_data)
        
        # For now, return local generation
        return self.generate_local_image(scene_data)
    
    def generate_scene_images(self, storyboard: List[Dict]) -> List[str]:
        """Generate images for all scenes in storyboard"""
        image_files = []
        
        for scene in storyboard:
            try:
                if self.use_local_generation:
                    filename = self.generate_local_image(scene)
                else:
                    filename = self.generate_ai_image(scene)
                
                image_files.append(filename)
            except Exception as e:
                print(f"Error generating image for scene {scene['scene']}: {e}")
                # Create a fallback image
                filename = f"error_scene_{scene['scene']}.png"
                image_files.append(filename)
        
        return image_files
    
    def get_image_url(self, filename: str) -> str:
        """Get the URL for a generated image"""
        return f"/static/generated_images/{filename}"
    
    def cleanup_old_images(self, max_files: int = 100):
        """Clean up old generated images to prevent storage overflow"""
        try:
            files = [f for f in os.listdir(self.images_dir) if f.endswith('.png')]
            if len(files) > max_files:
                # Sort by modification time and delete oldest
                files.sort(key=lambda x: os.path.getmtime(os.path.join(self.images_dir, x)))
                for old_file in files[:-max_files]:
                    os.remove(os.path.join(self.images_dir, old_file))
        except Exception as e:
            print(f"Error cleaning up images: {e}")

# Initialize image generator
image_generator = ImageGenerator()
