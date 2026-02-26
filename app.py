from flask import Flask, render_template, request, redirect, url_for, jsonify, send_file, Response
from storyboard import generate_storyboard
from file_manager import file_manager
import os
import json
import re

app = Flask(__name__)

def generate_title_from_text(text):
    """Generate a title from the first few words of the text"""
    # Take first 5-7 words and capitalize them
    words = text.strip().split()[:7]
    title = ' '.join(words)
    
    # Remove any trailing punctuation and add ellipsis if needed
    title = re.sub(r'[.!?]+$', '', title)
    if len(text.strip().split()) > 7:
        title += '...'
    
    return title.capitalize() if title else "Untitled Story"

@app.route("/", methods=["GET", "POST"])
def index():
    scenes = []
    story_saved = False
    
    if request.method == "POST":
        text = request.form["story"]
        scene_count = request.form.get("scene_count")
        language = request.form.get("language")
        
        if text.strip():
            # Convert scene_count to int if provided
            if scene_count and scene_count.strip():
                scene_count = int(scene_count)
            else:
                scene_count = None
            
            # Pass language to storyboard generation
            scenes = generate_storyboard(text, scene_count, language)
            
            try:
                story_id = file_manager.save_story(text, scenes)
                story_saved = True
            except Exception as e:
                print(f"Error saving story: {e}")
    
    return render_template("index.html", scenes=scenes, story_saved=story_saved)

@app.route("/history")
def history():
    """Display all saved stories"""
    try:
        stories = file_manager.get_all_stories()
        return render_template("history.html", stories=stories)
    except Exception as e:
        print(f"Error loading history: {e}")
        return render_template("history.html", stories=[])

@app.route("/story/<story_id>")
def view_story(story_id):
    """View a specific story with its scenes"""
    try:
        story = file_manager.get_story(story_id)
        if story:
            return render_template("view_story.html", story=story)
        else:
            return "Story not found", 404
    except Exception as e:
        print(f"Error loading story: {e}")
        return "Error loading story", 500

@app.route("/download_story/<story_id>")
def download_story(story_id):
    """Download a story as JSON file"""
    try:
        story = file_manager.get_story(story_id)
        if not story:
            return "Story not found", 404
        
        # Create a more readable filename
        safe_title = "".join(c for c in story['title'] if c.isalnum() or c.isspace()).rstrip()
        filename = f"{safe_title}_storyboard.json"
        
        # Create JSON content
        json_content = json.dumps(story, indent=2, ensure_ascii=False)
        
        # Send as file
        return Response(
            json_content,
            mimetype='application/json',
            headers={'Content-Disposition': f'attachment; filename={filename}'}
        )
    except Exception as e:
        print(f"Error downloading story: {e}")
        return "Error downloading story", 500

@app.route("/delete_story/<story_id>", methods=["POST"])
def delete_story(story_id):
    """Delete a story"""
    try:
        success = file_manager.delete_story(story_id)
        if success:
            return redirect(url_for('history'))
        else:
            return "Story not found", 404
    except Exception as e:
        print(f"Error deleting story: {e}")
        return "Error deleting story", 500

@app.route("/api/stories")
def api_stories():
    """API endpoint to get all stories"""
    try:
        stories = file_manager.get_all_stories()
        return jsonify(stories)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/story/<story_id>")
def api_story(story_id):
    """API endpoint to get a specific story"""
    try:
        story = file_manager.get_story(story_id)
        if story:
            return jsonify(story)
        else:
            return jsonify({"error": "Story not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)