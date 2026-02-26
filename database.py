import sqlite3
import json
from datetime import datetime
import os

class StoryDatabase:
    def __init__(self, db_path="storyboard.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create stories table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS stories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                original_text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create scenes table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scenes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                story_id INTEGER,
                scene_number INTEGER,
                description TEXT NOT NULL,
                camera_angle TEXT,
                mood TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (story_id) REFERENCES stories (id) ON DELETE CASCADE
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_story(self, title, original_text, scenes):
        """Save a story and its scenes to the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Insert story
            cursor.execute('''
                INSERT INTO stories (title, original_text)
                VALUES (?, ?)
            ''', (title, original_text))
            
            story_id = cursor.lastrowid
            
            # Insert scenes
            for scene in scenes:
                cursor.execute('''
                    INSERT INTO scenes (story_id, scene_number, description, camera_angle, mood)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    story_id,
                    scene['scene'],
                    scene['description'],
                    scene['camera'],
                    scene['mood']
                ))
            
            conn.commit()
            return story_id
            
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def get_all_stories(self):
        """Get all stories with their scene counts"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                s.id,
                s.title,
                s.original_text,
                s.created_at,
                s.updated_at,
                COUNT(sc.id) as scene_count
            FROM stories s
            LEFT JOIN scenes sc ON s.id = sc.story_id
            GROUP BY s.id
            ORDER BY s.created_at DESC
        ''')
        
        stories = []
        for row in cursor.fetchall():
            stories.append({
                'id': row[0],
                'title': row[1],
                'original_text': row[2],
                'created_at': row[3],
                'updated_at': row[4],
                'scene_count': row[5]
            })
        
        conn.close()
        return stories
    
    def get_story_with_scenes(self, story_id):
        """Get a specific story with all its scenes"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get story details
        cursor.execute('''
            SELECT id, title, original_text, created_at, updated_at
            FROM stories
            WHERE id = ?
        ''', (story_id,))
        
        story_row = cursor.fetchone()
        if not story_row:
            conn.close()
            return None
        
        story = {
            'id': story_row[0],
            'title': story_row[1],
            'original_text': story_row[2],
            'created_at': story_row[3],
            'updated_at': story_row[4],
            'scenes': []
        }
        
        # Get scenes
        cursor.execute('''
            SELECT scene_number, description, camera_angle, mood
            FROM scenes
            WHERE story_id = ?
            ORDER BY scene_number
        ''', (story_id,))
        
        for scene_row in cursor.fetchall():
            story['scenes'].append({
                'scene': scene_row[0],
                'description': scene_row[1],
                'camera': scene_row[2],
                'mood': scene_row[3]
            })
        
        conn.close()
        return story
    
    def delete_story(self, story_id):
        """Delete a story and all its scenes"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            # Scenes will be deleted automatically due to FOREIGN KEY constraint
            cursor.execute('DELETE FROM stories WHERE id = ?', (story_id,))
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def update_story_title(self, story_id, new_title):
        """Update the title of a story"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE stories 
                SET title = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (new_title, story_id))
            conn.commit()
            return True
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

# Initialize database instance
db = StoryDatabase()
