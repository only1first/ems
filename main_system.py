# main_system.py - Complete AI system
import os
import sys
import io
import base64

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

try:
    import numpy as np
    from PIL import Image, ImageDraw
except Exception as e:
    print("Missing required packages. Run: pip install -r requirements.txt")
    print("Error detail:", e)
    raise

try:
    from text_model import AdvancedTextAI as TextAI
    print("✓ Advanced AI loaded with web search capabilities")
except ImportError as e:
    print(f"Warning: Could not import AdvancedTextAI: {e}")
    class TextAI:
        def __init__(self):
            self.qa = {}
        def add_knowledge(self, q, a):
            self.qa[q.lower()] = a
        def respond(self, text):
            return "TextAI not available. Install scikit-learn."
        def get_stats(self):
            return {'total_knowledge': 0}

class SimpleImageGenerator:
    """Create simple cartoon images based on prompts."""
    def __init__(self, size=256):
        self.size = size

    def generate_face(self, prompt="a face"):
        """Generate an image based on the prompt"""
        p_lower = prompt.lower()
        
        # Detect what to generate
        if any(word in p_lower for word in ['cat', 'kitten', 'kitty']):
            return self.generate_cat(prompt)
        elif any(word in p_lower for word in ['dog', 'puppy']):
            return self.generate_dog(prompt)
        else:
            return self.generate_human_face(prompt)
    
    def generate_cat(self, prompt="a cat"):
        """Generate a simple cat image"""
        s = self.size
        img = Image.new("RGB", (s, s), (255, 250, 240))  # Cream background
        draw = ImageDraw.Draw(img)
        
        # Cat head (rounded)
        head = [s*0.2, s*0.25, s*0.8, s*0.75]
        draw.ellipse(head, fill=(255, 200, 100), outline=(200, 150, 50))
        
        # Ears (triangles approximated with polygons)
        left_ear = [(s*0.25, s*0.3), (s*0.2, s*0.1), (s*0.35, s*0.25)]
        right_ear = [(s*0.75, s*0.3), (s*0.8, s*0.1), (s*0.65, s*0.25)]
        draw.polygon(left_ear, fill=(255, 200, 100), outline=(200, 150, 50))
        draw.polygon(right_ear, fill=(255, 200, 100), outline=(200, 150, 50))
        
        # Inner ears (pink)
        draw.polygon([(s*0.27, s*0.25), (s*0.23, s*0.15), (s*0.32, s*0.23)], fill=(255, 180, 180))
        draw.polygon([(s*0.73, s*0.25), (s*0.77, s*0.15), (s*0.68, s*0.23)], fill=(255, 180, 180))
        
        # Eyes
        eye_y = s * 0.45
        draw.ellipse([s*0.35, eye_y-s*0.06, s*0.42, eye_y+s*0.06], fill=(50, 150, 50))
        draw.ellipse([s*0.58, eye_y-s*0.06, s*0.65, eye_y+s*0.06], fill=(50, 150, 50))
        # Pupils
        draw.ellipse([s*0.37, eye_y-s*0.03, s*0.40, eye_y+s*0.03], fill=(10, 10, 10))
        draw.ellipse([s*0.60, eye_y-s*0.03, s*0.63, eye_y+s*0.03], fill=(10, 10, 10))
        
        # Nose
        draw.polygon([(s*0.5, s*0.55), (s*0.47, s*0.52), (s*0.53, s*0.52)], fill=(255, 150, 150))
        
        # Mouth
        draw.arc([s*0.42, s*0.55, s*0.48, s*0.62], 0, 180, fill=(100, 50, 50), width=2)
        draw.arc([s*0.52, s*0.55, s*0.58, s*0.62], 0, 180, fill=(100, 50, 50), width=2)
        
        # Whiskers
        for i in range(3):
            y = s*0.54 + i*s*0.04
            draw.line([(s*0.2, y), (s*0.35, y)], fill=(100, 100, 100), width=1)
            draw.line([(s*0.65, y), (s*0.8, y)], fill=(100, 100, 100), width=1)
        
        return np.array(img)
    
    def generate_dog(self, prompt="a dog"):
        """Generate a simple dog image"""
        s = self.size
        img = Image.new("RGB", (s, s), (240, 255, 240))  # Light green background
        draw = ImageDraw.Draw(img)
        
        # Dog head
        head = [s*0.25, s*0.3, s*0.75, s*0.8]
        draw.ellipse(head, fill=(180, 140, 100), outline=(140, 100, 60))
        
        # Floppy ears
        left_ear = [s*0.2, s*0.35, s*0.3, s*0.6]
        right_ear = [s*0.7, s*0.35, s*0.8, s*0.6]
        draw.ellipse(left_ear, fill=(160, 120, 80))
        draw.ellipse(right_ear, fill=(160, 120, 80))
        
        # Eyes
        eye_y = s * 0.5
        draw.ellipse([s*0.37, eye_y-s*0.05, s*0.44, eye_y+s*0.05], fill=(80, 50, 30))
        draw.ellipse([s*0.56, eye_y-s*0.05, s*0.63, eye_y+s*0.05], fill=(80, 50, 30))
        # Shine
        draw.ellipse([s*0.39, eye_y-s*0.02, s*0.41, eye_y], fill=(255, 255, 255))
        draw.ellipse([s*0.58, eye_y-s*0.02, s*0.60, eye_y], fill=(255, 255, 255))
        
        # Nose
        draw.ellipse([s*0.47, s*0.6, s*0.53, s*0.65], fill=(40, 40, 40))
        
        # Mouth
        draw.arc([s*0.4, s*0.6, s*0.6, s*0.72], 0, 180, fill=(100, 60, 40), width=2)
        
        # Tongue
        draw.ellipse([s*0.47, s*0.67, s*0.53, s*0.72], fill=(255, 150, 150))
        
        return np.array(img)
    
    def generate_human_face(self, prompt="a face"):
        s = self.size
        # Create white background
        img = Image.new("RGB", (s, s), (240, 240, 240))
        draw = ImageDraw.Draw(img)

        # Face ellipse
        face_bbox = [s*0.15, s*0.12, s*0.85, s*0.88]
        draw.ellipse(face_bbox, fill=(245, 205, 150), outline=(120, 80, 40))

        # Eyes
        eye_y = s * 0.42
        eye_w = s * 0.1
        eye_h = s * 0.08
        left_eye = [s*0.32 - eye_w, eye_y - eye_h, s*0.32 + eye_w, eye_y + eye_h]
        right_eye = [s*0.68 - eye_w, eye_y - eye_h, s*0.68 + eye_w, eye_y + eye_h]
        draw.ellipse(left_eye, fill=(255,255,255), outline=(0,0,0))
        draw.ellipse(right_eye, fill=(255,255,255), outline=(0,0,0))
        # Pupils
        pupil_size = s * 0.04
        draw.ellipse([s*0.32 - pupil_size, eye_y - pupil_size, s*0.32 + pupil_size, eye_y + pupil_size], fill=(30,30,30))
        draw.ellipse([s*0.68 - pupil_size, eye_y - pupil_size, s*0.68 + pupil_size, eye_y + pupil_size], fill=(30,30,30))

        # Mouth
        mouth = [s*0.35, s*0.62, s*0.65, s*0.76]
        draw.ellipse(mouth, fill=(180,60,60))
        # small tongue
        draw.rectangle([s*0.48, s*0.68, s*0.52, s*0.74], fill=(255,140,140))

        # Optionally add text derived from prompt (kept small)
        # draw.text((10, s-18), prompt[:40], fill=(80,80,80))

        arr = np.array(img)
        return arr

class MyAISystem:
    def __init__(self):
        self.text_ai = TextAI()
        self.image_gen = SimpleImageGenerator()
        
        # Add conversational personality
        try:
            from personality import ConversationalAI
            self.conversational_ai = ConversationalAI(self.text_ai)
        except ImportError:
            self.conversational_ai = None

    def process_request(self, user_input):
        """Process user request and return response with image if needed"""
        if not user_input:
            return {'response': '', 'image': None}
        
        # Use conversational AI if available
        if self.conversational_ai:
            response = self.conversational_ai.respond(user_input)
        else:
            response = self.text_ai.respond(user_input)

        # Check if image generation is requested
        image_data = None
        u_lower = (user_input or "").lower()
        if any(word in u_lower for word in ['image', 'generate', 'create', 'face', 'picture', 'draw']):
            try:
                image = self.image_gen.generate_face(user_input)
                image_data = self.image_to_base64(image)
            except Exception as e:
                print(f"Image generation error: {e}")

        return {
            'response': response,
            'image': image_data
        }
    
    def image_to_base64(self, image_array):
        """Convert numpy array to base64 for web display"""
        img = Image.fromarray(image_array.astype('uint8'))
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode()

def reload_system(ai):
    """Hot reload modules without restarting"""
    import importlib
    try:
        # Reload modules
        if 'text_model' in sys.modules:
            importlib.reload(sys.modules['text_model'])
        if 'personality' in sys.modules:
            importlib.reload(sys.modules['personality'])
        if 'web_researcher' in sys.modules:
            importlib.reload(sys.modules['web_researcher'])
        
        # Reinitialize AI system
        from text_model import AdvancedTextAI as TextAI
        ai.text_ai = TextAI()
        
        from personality import ConversationalAI
        ai.conversational_ai = ConversationalAI(ai.text_ai)
        
        print("✓ System reloaded successfully!")
        return True
    except Exception as e:
        print(f"❌ Reload failed: {e}")
        return False

if __name__ == "__main__":
    # Simple CLI to test the system
    try:
        ai = MyAISystem()
    except Exception as e:
        print("Failed to initialize MyAISystem:", e)
        sys.exit(1)

    stats = ai.text_ai.get_stats()
    print(f"MyAISystem ready! Knowledge base: {stats['total_knowledge']} items")
    print("Commands:")
    print("  teach <question> | <answer> - Teach me manually")
    print("  learn <topic> - Auto-learn from web")
    print("  sources - Show sources from last answer")
    print("  stats - Show knowledge statistics")
    print("  reload - Reload system after code changes (no restart needed!)")
    print("  exit - Quit")
    print("\n💡 Tip: Right-click to copy text. Use 'exit' to quit (not Ctrl+C)")
    print("\nAsk any question - I'll search the web if I don't know!")
    
    while True:
        try:
            user = input("\nYou> ").strip()
        except KeyboardInterrupt:
            # Don't exit on Ctrl+C, just show a message
            print("\n\n💡 Use 'exit' command to quit. Ctrl+C is disabled to allow text copying.")
            continue
        except EOFError:
            print("\nExiting.")
            break
        if not user:
            continue
        if user.lower() in ("exit", "quit"):
            print("Goodbye.")
            break
        
        # Handle teach command
        if user.lower().startswith("teach "):
            parts = user[6:].split("|")
            if len(parts) == 2:
                q, a = parts[0].strip(), parts[1].strip()
                ai.text_ai.add_knowledge(q, a)
                print(f"✓ Learned! Now I know {ai.text_ai.get_stats()['total_knowledge']} things.")
            else:
                print("Format: teach <question> | <answer>")
            continue
        
        # Handle auto-learn from web
        if user.lower().startswith("learn "):
            topic = user[6:].strip()
            if hasattr(ai.text_ai, 'learn_topic_from_web'):
                result = ai.text_ai.learn_topic_from_web(topic)
                print(f"✓ {result}")
            else:
                print("Web learning not available. Install: pip install requests beautifulsoup4 duckduckgo-search")
            continue
        
        if user.lower() == "stats":
            s = ai.text_ai.get_stats()
            print(f"📊 Knowledge items: {s['total_knowledge']}")
            print(f"📊 Vocabulary size: {s.get('vocabulary_size', 0)}")
            print(f"📊 Trained: {s['trained']}")
            continue
        
        if user.lower() == "reload":
            reload_system(ai)
            continue
        
        # Handle sources command
        if user.lower() == "sources":
            if hasattr(ai, 'conversational_ai') and ai.conversational_ai:
                print(ai.conversational_ai.show_sources())
            else:
                print("No sources available.")
            continue
            
        result = ai.process_request(user)
        print("AI>", result.get("response"))
        if result.get("image"):
            out_path = os.path.join(os.path.dirname(__file__), "output.png")
            try:
                with open(out_path, "wb") as f:
                    f.write(base64.b64decode(result["image"]))
                print(f"🖼️  Image saved to: {out_path}")
            except Exception as e:
                print("Failed to save image:", e)