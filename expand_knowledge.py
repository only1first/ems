# expand_knowledge.py - Bulk add knowledge to expand vocabulary
from text_model import AdvancedTextAI
import json

def add_bulk_knowledge():
    """Add comprehensive knowledge to expand vocabulary"""
    
    ai = AdvancedTextAI()
    
    print("📚 Current stats:")
    stats = ai.get_stats()
    print(f"   Knowledge: {stats['total_knowledge']}")
    print(f"   Vocabulary: {stats['vocabulary_size']}")
    
    # Comprehensive knowledge base across different topics
    knowledge_sets = {
        "Technology": [
            ("What is Python?", "Python is a high-level, interpreted programming language known for its simplicity and readability. It's widely used in web development, data science, AI, and automation."),
            ("What is JavaScript?", "JavaScript is a programming language primarily used for web development. It runs in browsers and enables interactive web pages, along with server-side development via Node.js."),
            ("What is cloud computing?", "Cloud computing delivers computing services over the internet, including servers, storage, databases, networking, and software, allowing flexible resources and economies of scale."),
            ("What is blockchain?", "Blockchain is a decentralized, distributed ledger technology that records transactions across multiple computers securely and transparently, forming the basis of cryptocurrencies."),
            ("What is API?", "API (Application Programming Interface) is a set of protocols and tools that allows different software applications to communicate with each other."),
        ],
        
        "Science": [
            ("What is photosynthesis?", "Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to create oxygen and energy in the form of sugar."),
            ("What is DNA?", "DNA (Deoxyribonucleic Acid) is a molecule that carries genetic instructions for the development, functioning, and reproduction of all living organisms."),
            ("What is gravity?", "Gravity is a fundamental force of nature that causes objects with mass to attract each other. On Earth, it gives weight to physical objects and causes them to fall."),
            ("What is evolution?", "Evolution is the process by which species of organisms change over time through genetic variation and natural selection, adapting to their environment."),
            ("What is the Big Bang?", "The Big Bang theory describes how the universe expanded from an extremely hot and dense initial state about 13.8 billion years ago."),
        ],
        
        "History": [
            ("What was World War II?", "World War II (1939-1945) was a global conflict involving most of the world's nations, divided into Allies and Axis powers, resulting in 70-85 million deaths."),
            ("What was the Renaissance?", "The Renaissance was a period of cultural, artistic, and intellectual rebirth in Europe from the 14th to 17th century, marking the transition from medieval to modern times."),
            ("Who was Leonardo da Vinci?", "Leonardo da Vinci (1452-1519) was an Italian polymath renowned as a painter, scientist, inventor, and engineer. He created masterpieces like the Mona Lisa and The Last Supper."),
            ("What was the Industrial Revolution?", "The Industrial Revolution (1760-1840) was a period of major industrialization involving the transition from hand production to machines, new chemical and iron production processes."),
            ("Who was Albert Einstein?", "Albert Einstein (1879-1955) was a theoretical physicist who developed the theory of relativity, one of the two pillars of modern physics. He won the Nobel Prize in 1921."),
        ],
        
        "Geography": [
            ("What is the largest ocean?", "The Pacific Ocean is the largest and deepest ocean on Earth, covering more than 63 million square miles and containing more than half of Earth's free water."),
            ("Where is Mount Everest?", "Mount Everest is located in the Himalayas on the border between Nepal and Tibet. At 29,032 feet (8,849 meters), it's the highest mountain above sea level."),
            ("What is the Amazon rainforest?", "The Amazon rainforest is the world's largest tropical rainforest, covering 2.1 million square miles across nine South American countries, primarily Brazil."),
            ("What is the Sahara Desert?", "The Sahara is the world's largest hot desert, covering 3.6 million square miles across North Africa. It's roughly the size of the United States."),
            ("What are the Seven Continents?", "The seven continents are Asia, Africa, North America, South America, Antarctica, Europe, and Australia. They cover about 29% of Earth's surface."),
        ],
        
        "Health & Medicine": [
            ("What are vitamins?", "Vitamins are organic compounds essential for normal growth and nutrition, required in small quantities and obtained from food as the body cannot synthesize them sufficiently."),
            ("What is the immune system?", "The immune system is the body's defense mechanism against infectious organisms and other invaders, using a complex network of cells, tissues, and organs."),
            ("What is diabetes?", "Diabetes is a chronic disease that occurs when the pancreas doesn't produce enough insulin or when the body can't effectively use the insulin it produces, leading to high blood sugar."),
            ("What is blood pressure?", "Blood pressure is the force of blood pushing against artery walls. It's measured in millimeters of mercury (mmHg) with two numbers: systolic (pressure during heartbeats) and diastolic (between beats)."),
            ("What are antibiotics?", "Antibiotics are medicines that fight bacterial infections by killing bacteria or preventing their reproduction. They don't work against viruses like colds or flu."),
        ],
        
        "Arts & Literature": [
            ("What is Shakespeare known for?", "William Shakespeare (1564-1616) was an English playwright and poet, considered the greatest writer in English literature. He wrote 37 plays including Hamlet, Romeo and Juliet, and Macbeth."),
            ("What is classical music?", "Classical music refers to Western art music tradition from roughly 1750-1820, characterized by clarity, balance, and formal structure. Composers include Mozart, Beethoven, and Haydn."),
            ("What is impressionism?", "Impressionism is an art movement from the 1860s-1880s characterized by small, visible brush strokes, emphasis on light, ordinary subject matter, and unusual visual angles."),
            ("What is poetry?", "Poetry is a literary form using aesthetic and rhythmic qualities of language to evoke meanings beyond literal prose. It often employs meter, rhyme, and figurative language."),
            ("What is the Mona Lisa?", "The Mona Lisa is a portrait painting by Leonardo da Vinci from the early 16th century. It's famous for the subject's enigmatic smile and is housed in the Louvre Museum."),
        ],
        
        "Business & Economics": [
            ("What is inflation?", "Inflation is the rate at which the general level of prices for goods and services rises, causing purchasing power to fall. Central banks attempt to limit inflation to keep the economy running smoothly."),
            ("What is GDP?", "GDP (Gross Domestic Product) is the total monetary value of all goods and services produced within a country's borders in a specific time period, used to measure economic health."),
            ("What is cryptocurrency?", "Cryptocurrency is a digital or virtual currency secured by cryptography, making it nearly impossible to counterfeit. Most cryptocurrencies are decentralized networks based on blockchain technology."),
            ("What is supply and demand?", "Supply and demand is an economic model determining prices in a market. Supply is how much of a product is available; demand is how much people want it. Prices adjust to balance both."),
            ("What is entrepreneurship?", "Entrepreneurship is the process of starting and running a new business venture, taking on financial risks with the goal of profit and innovation."),
        ],
    }
    
    print(f"\n📖 Adding knowledge across {len(knowledge_sets)} categories...\n")
    
    total_added = 0
    for category, qa_pairs in knowledge_sets.items():
        print(f"Adding {category}...")
        for question, answer in qa_pairs:
            ai.add_knowledge(question, answer)
            total_added += 1
    
    print(f"\n✅ Added {total_added} knowledge items!")
    
    new_stats = ai.get_stats()
    print(f"\n📊 New stats:")
    print(f"   Knowledge: {stats['total_knowledge']} → {new_stats['total_knowledge']} (+{new_stats['total_knowledge'] - stats['total_knowledge']})")
    print(f"   Vocabulary: {stats['vocabulary_size']} → {new_stats['vocabulary_size']} (+{new_stats['vocabulary_size'] - stats['vocabulary_size']})")
    
    return ai

def add_custom_knowledge():
    """Interactive mode to add custom knowledge"""
    ai = AdvancedTextAI()
    
    print("\n📝 Custom Knowledge Entry")
    print("=" * 60)
    
    while True:
        question = input("\nQuestion (or 'done' to finish): ").strip()
        if question.lower() == 'done':
            break
        
        answer = input("Answer: ").strip()
        
        if question and answer:
            ai.add_knowledge(question, answer)
            print("✓ Added!")
        else:
            print("❌ Both question and answer required")
    
    stats = ai.get_stats()
    print(f"\n📊 Final stats: {stats['total_knowledge']} knowledge items, {stats['vocabulary_size']} vocabulary size")

def import_from_file(filename):
    """Import knowledge from JSON file"""
    ai = AdvancedTextAI()
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if isinstance(data, list):
            for item in data:
                if 'q' in item and 'a' in item:
                    ai.add_knowledge(item['q'], item['a'])
        
        stats = ai.get_stats()
        print(f"✅ Imported from {filename}")
        print(f"📊 Stats: {stats['total_knowledge']} knowledge items, {stats['vocabulary_size']} vocabulary")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    import sys
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')
    
    print("""
====================================================
        Expand AI Vocabulary & Knowledge            
====================================================

The vocabulary grows by adding diverse knowledge!
Each unique word/phrase adds to the vocabulary.
    """)
    
    print("\nOptions:")
    print("1. Add comprehensive knowledge (35 topics)")
    print("2. Add custom knowledge interactively")
    print("3. Import from file")
    
    choice = input("\nChoice (1-3): ").strip()
    
    if choice == "1":
        add_bulk_knowledge()
    elif choice == "2":
        add_custom_knowledge()
    elif choice == "3":
        filename = input("JSON filename: ").strip()
        import_from_file(filename)
    
    print("\n💡 Restart your web server to see the new vocabulary size!")
