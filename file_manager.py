import json
import os
from datetime import datetime
import re
from pathlib import Path

class StoryFileManager:
    def __init__(self, stories_dir="stories"):
        self.stories_dir = Path(stories_dir)
        self.stories_dir.mkdir(exist_ok=True)
    
    def generate_safe_filename(self, title):
        """Generate a safe filename from title"""
        # Remove special characters and replace spaces with underscores
        safe_name = re.sub(r'[^\w\s-]', '', title)
        safe_name = re.sub(r'[-\s]+', '_', safe_name)
        
        # Add timestamp to make it unique
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{safe_name}_{timestamp}.json"
        
        return filename
    
    def generate_title_from_text(self, text):
        """Generate a title from the first few words of the text"""
        words = text.strip().split()[:7]
        title = ' '.join(words)
        
        # Remove any trailing punctuation and add ellipsis if needed
        title = re.sub(r'[.!?]+$', '', title)
        if len(text.strip().split()) > 7:
            title += '...'
        
        return title.capitalize() if title else "Untitled Story"
    
    def save_story(self, original_text, scenes):
        """Save a story as a JSON file"""
        title = self.generate_title_from_text(original_text)
        filename = self.generate_safe_filename(title)
        
        story_data = {
            "id": filename.replace('.json', ''),
            "title": title,
            "original_text": original_text,
            "scenes": scenes,
            "created_at": datetime.now().isoformat(),
            "scene_count": len(scenes)
        }
        
        filepath = self.stories_dir / filename
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(story_data, f, indent=2, ensure_ascii=False)
            return story_data["id"]
        except Exception as e:
            raise Exception(f"Error saving story: {e}")
    
    def get_all_stories(self):
        """Get all saved stories"""
        stories = []
        
        try:
            for filepath in self.stories_dir.glob("*.json"):
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        story_data = json.load(f)
                        stories.append(story_data)
                except Exception as e:
                    print(f"Error reading file {filepath}: {e}")
                    continue
            
            # Sort by creation date (newest first)
            stories.sort(key=lambda x: x.get('created_at', ''), reverse=True)
            
        except Exception as e:
            print(f"Error reading stories directory: {e}")
        
        return stories
    
    def get_story(self, story_id):
        """Get a specific story by ID"""
        # Find the file with this ID
        for filepath in self.stories_dir.glob("*.json"):
            if filepath.stem == story_id:
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        return json.load(f)
                except Exception as e:
                    print(f"Error reading story {story_id}: {e}")
                    return None
        
        return None
    
    def delete_story(self, story_id):
        """Delete a story file"""
        for filepath in self.stories_dir.glob("*.json"):
            if filepath.stem == story_id:
                try:
                    filepath.unlink()
                    return True
                except Exception as e:
                    raise Exception(f"Error deleting story: {e}")
        
        return False
    
    def update_story_title(self, story_id, new_title):
        """Update the title of a story"""
        story = self.get_story(story_id)
        if not story:
            return False
        
        # Update the title
        story['title'] = new_title
        story['updated_at'] = datetime.now().isoformat()
        
        # Find and update the file
        for filepath in self.stories_dir.glob("*.json"):
            if filepath.stem == story_id:
                try:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        json.dump(story, f, indent=2, ensure_ascii=False)
                    return True
                except Exception as e:
                    raise Exception(f"Error updating story: {e}")
        
        return False
    
    def get_story_file_path(self, story_id):
        """Get the file path for a story"""
        for filepath in self.stories_dir.glob("*.json"):
            if filepath.stem == story_id:
                return filepath
        return None

# Initialize file manager instance
file_manager = StoryFileManager()
