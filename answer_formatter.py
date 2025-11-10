# answer_formatter.py - Format answers beautifully like ChatGPT
import re

class AnswerFormatter:
    def __init__(self):
        self.nba_players = {
            'michael jordan': '🐐', 'lebron james': '👑', 'kobe bryant': '🐍',
            'stephen curry': '🎯', 'steph curry': '🎯', 'shaq': '💪', 'shaquille': '💪',
            'magic johnson': '✨', 'larry bird': '🦅', 'kareem': '⭐'
        }
        
        self.country_flags = {
            'usa': '🇺🇸', 'united states': '🇺🇸', 'america': '🇺🇸',
            'uk': '🇬🇧', 'united kingdom': '🇬🇧', 'britain': '🇬🇧', 'england': '🇬🇧',
            'canada': '🇨🇦', 'australia': '🇦🇺', 'india': '🇮🇳', 'china': '🇨🇳',
            'japan': '🇯🇵', 'germany': '🇩🇪', 'france': '🇫🇷', 'spain': '🇪🇸',
            'mexico': '🇲🇽', 'brazil': '🇧🇷', 'russia': '🇷🇺', 'south korea': '🇰🇷',
            'italy': '🇮🇹', 'netherlands': '🇳🇱', 'sweden': '🇸🇪', 'norway': '🇳🇴',
            'denmark': '🇩🇰', 'finland': '🇫🇮', 'poland': '🇵🇱', 'ireland': '🇮🇪',
            'new zealand': '🇳🇿', 'singapore': '🇸🇬', 'philippines': '🇵🇭',
            'nigeria': '🇳🇬', 'south africa': '🇿🇦', 'pakistan': '🇵🇰',
            'argentina': '🇦🇷', 'colombia': '🇨🇴', 'peru': '🇵🇪', 'chile': '🇨🇱',
        }
        
    def format_country_list(self, text):
        """Format country mentions with flags"""
        formatted = text
        for country, flag in self.country_flags.items():
            # Case insensitive replace
            pattern = re.compile(re.escape(country), re.IGNORECASE)
            formatted = pattern.sub(f"{flag} {country.title()}", formatted, count=1)
        return formatted
    
    def format_statistics_answer(self, question, raw_answer):
        """Format statistical/data answers beautifully"""
        # Check if this is a statistics/country/ranking question
        q_lower = question.lower()
        
        if any(word in q_lower for word in ['nba', 'basketball', 'player', 'star', 'athlete']):
            return self._format_nba_answer(question, raw_answer)
        elif any(word in q_lower for word in ['countries', 'nations', 'most', 'top', 'percentage', 'statistics']):
            return self._format_as_ranked_list(question, raw_answer)
        elif 'news' in q_lower or 'latest' in q_lower:
            return self._format_as_news(raw_answer)
        else:
            return self._format_general(raw_answer)
    
    def _format_as_ranked_list(self, question, text):
        """Format as a clean ranked list with emojis"""
        lines = text.split('\n')
        formatted_lines = []
        
        # Add intro
        if 'english' in question.lower():
            intro = "🌍 Here are the countries with the most English speakers:\n"
        elif 'spanish' in question.lower():
            intro = "🌍 Here are the countries where Spanish is most spoken:\n"
        else:
            intro = "📊 Here are the results:\n"
        
        formatted_lines.append(intro)
        
        # Process each line
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Add flags to countries
            line = self.format_country_list(line)
            
            # Format numbers with emojis
            if any(char.isdigit() for char in line):
                # Highlight numbers
                line = re.sub(r'(\d+\.?\d*)\s*(million|billion|%)', r'**\1 \2**', line, flags=re.IGNORECASE)
            
            # Make it a bullet if not already numbered
            if not line[0].isdigit() and not line.startswith(('•', '-', '→', '🇺', '🇬', '🇨', '🇦', '🇮', '🇯')):
                line = f"• {line}"
            
            formatted_lines.append(line)
        
        # Add summary section
        formatted_lines.append("\n📌 Key Points:")
        formatted_lines.append("• This data represents native and/or total speakers")
        formatted_lines.append("• Population and language use can vary by region")
        
        return '\n'.join(formatted_lines)
    
    def _format_as_news(self, text):
        """Format news updates cleanly"""
        lines = text.split('\n')
        formatted = []
        
        formatted.append("📰 Latest Updates:\n")
        
        for i, line in enumerate(lines, 1):
            line = line.strip()
            if not line or line.startswith('Here are'):
                continue
            
            # Clean up numbering
            line = re.sub(r'^\d+\.\s*', '', line)
            
            # Add news emoji and format
            if line:
                formatted.append(f"🔹 {line}\n")
        
        return '\n'.join(formatted)
    
    def _format_nba_answer(self, question, text):
        """Format NBA/sports answers with rich structure"""
        lines = text.split('\n')
        q_lower = question.lower()
        
        # Check if asking about current vs all-time
        is_current = any(word in q_lower for word in ['now', 'today', 'current', 'currently', '2025', '2024', 'this year', 'right now'])
        
        # Create comprehensive intro
        if is_current:
            intro = "Great question! 🏀 Here are the current biggest stars in the NBA (2024-25 season):\n\n"
            section_title = "🌟 **Current Top NBA Stars:**\n"
        else:
            intro = "That's one of the most debated questions in basketball! 🏀 Here's a comprehensive breakdown:\n\n"
            section_title = "🏆 **Greatest NBA Stars of All Time:**\n"
        
        formatted = [intro]
        formatted.append(section_title)
        
        # Format the search results with better structure
        for i, line in enumerate(lines[:5], 1):
            line = line.strip()
            if line and len(line) > 20:
                # Clean up the line
                line = re.sub(r'^\d+\.\s*', '', line)
                
                # Add player emojis if found
                for player, emoji in self.nba_players.items():
                    if player in line.lower():
                        line = f"{emoji} {line}"
                        break
                else:
                    line = f"⭐ {line}"
                
                formatted.append(line)
        
        # Add summary based on context
        formatted.append("\n\n📊 **Quick Summary:**")
        
        if is_current:
            # Current stars summary
            formatted.append("The biggest current NBA stars are typically:")
            formatted.append("• **Nikola Jokić** 🏆 - Reigning MVP, dominant center")
            formatted.append("• **Giannis Antetokounmpo** 💪 - 2× MVP, Championship winner")
            formatted.append("• **Luka Dončić** ⭐ - Elite scorer and playmaker")
            formatted.append("• **Stephen Curry** 🎯 - Still at elite level, all-time great shooter")
            formatted.append("• **LeBron James** 👑 - Defying age, still top performer")
            
            formatted.append("\n💬 Right now, most analysts point to **Nikola Jokić** or **Giannis** as the best players, though LeBron's longevity is remarkable.")
        else:
            # All-time summary
            formatted.append("• **Michael Jordan** 🐐 - Most consider him the GOAT (6 championships, cultural icon)")
            formatted.append("• **LeBron James** 👑 - All-time leading scorer, 4 championships, 20+ year dominance")
            formatted.append("• **Kobe Bryant** 🐍 - 5 championships, legendary work ethic")
            formatted.append("• **Stephen Curry** 🎯 - Changed modern basketball with 3-point shooting")
            
            formatted.append("\n💬 Most experts say **Michael Jordan** is the biggest NBA star of all time due to championships, influence, and global impact.")
        
        return '\n'.join(formatted)
    
    def _format_general(self, text):
        """Format general answers with clean structure"""
        # Add relevant emojis based on content
        if 'crypto' in text.lower() or 'bitcoin' in text.lower():
            text = f"₿ {text}"
        elif 'forex' in text.lower() or 'trading' in text.lower():
            text = f"💱 {text}"
        
        # Format bullet points
        lines = text.split('\n')
        formatted = []
        for line in lines:
            line = line.strip()
            if line and not line.startswith(('•', '-', '→')):
                if line[0].isdigit() and '. ' in line:
                    line = f"• {line[line.index('. ')+2:]}"
            if line:
                formatted.append(line)
        
        return '\n'.join(formatted)
