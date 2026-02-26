import re
from typing import Dict, List, Tuple

class LanguageProcessor:
    """Multilingual language detection and processing for story narration"""
    
    def __init__(self):
        # Language patterns and characteristics
        self.language_patterns = {
            'english': {
                'common_words': ['the', 'and', 'is', 'in', 'to', 'of', 'a', 'that', 'it', 'with', 'for', 'as', 'on', 'be', 'at', 'by', 'this', 'have', 'from', 'or', 'one', 'had', 'but', 'not', 'what', 'all', 'were', 'we', 'when', 'your', 'can', 'said', 'there', 'each', 'which', 'she', 'do', 'how', 'their', 'if', 'will', 'up', 'other', 'about', 'out', 'many', 'then', 'them', 'these', 'so', 'some', 'her', 'would', 'make', 'like', 'into', 'him', 'two', 'more', 'very', 'what', 'know', 'just', 'first', 'get', 'over', 'think', 'where', 'much', 'go', 'well', 'time', 'through', 'back', 'may', 'only', 'see', 'way', 'could', 'now', 'than', 'come', 'its', 'who', 'oil', 'sit', 'day', 'did', 'get', 'has', 'him', 'his', 'how', 'man', 'new', 'now', 'old', 'see', 'two', 'way', 'who', 'boy', 'did', 'number', 'no', 'part', 'people', 'she', 'may', 'than', 'him', 'old', 'see', 'way', 'who', 'boy', 'did', 'its', 'let', 'put', 'say', 'she', 'too', 'use'],
                'sentence_endings': ['.', '!', '?'],
                'scene_transitions': ['meanwhile', 'suddenly', 'then', 'next', 'after', 'later', 'however', 'but', 'when', 'as', 'while'],
                'direction': 'ltr'
            },
            'hindi': {
                'common_words': ['और', 'है', 'को', 'में', 'से', 'पर', 'के', 'लिए', 'यह', 'वह', 'ने', 'था', 'थी', 'होगा', 'होगी', 'कर', 'कि', 'जो', 'भी', 'सभी', 'एक', 'दो', 'तीन', 'चार', 'पांच', 'छह', 'सात', 'आठ', 'नौ', 'दस'],
                'sentence_endings': ['।', '!', '?'],
                'scene_transitions': ['इसके बाद', 'अचानक', 'फिर', 'तब', 'बाद में', 'हालांकि', 'पर', 'जब', 'जबकि', 'जब तक'],
                'direction': 'ltr'
            },
            'spanish': {
                'common_words': ['el', 'la', 'de', 'que', 'y', 'a', 'en', 'un', 'es', 'se', 'no', 'te', 'lo', 'le', 'da', 'su', 'por', 'son', 'con', 'para', 'como', 'las', 'del', 'los', 'una', 'mi', 'me', 'si', 'ya', 'todo', 'esta', 'pero', 'más', 'hacer', 'muy', 'puede', 'bien', 'donde', 'cuando', 'sobre', 'ser', 'tienen', 'este', 'desde', 'hasta', 'tanto', 'todos', 'estos', 'otro', 'cual', 'algún', 'poco', 'tiempo', 'poder', 'ver', 'día', 'cosa', 'gran'],
                'sentence_endings': ['.', '!', '?'],
                'scene_transitions': ['mientras tanto', 'de repente', 'entonces', 'después', 'luego', 'sin embargo', 'pero', 'cuando', 'mientras'],
                'direction': 'ltr'
            },
            'french': {
                'common_words': ['le', 'de', 'et', 'à', 'un', 'il', 'être', 'et', 'en', 'avoir', 'que', 'pour', 'dans', 'ce', 'son', 'une', 'sur', 'avec', 'ne', 'se', 'pas', 'tout', 'plus', 'par', 'grand', 'en', 'être', 'et', 'à', 'il', 'avoir', 'ne', 'je', 'son', 'que', 'se', 'qui', 'ce', 'dans', 'en', 'le', 'à', 'un', 'il', 'être', 'et', 'en', 'avoir', 'que', 'pour', 'dans', 'ce', 'son', 'une', 'sur', 'avec', 'ne', 'se', 'pas', 'tout', 'plus', 'par', 'grand'],
                'sentence_endings': ['.', '!', '?'],
                'scene_transitions': ['pendant ce temps', 'soudain', 'alors', 'ensuite', 'après', 'cependant', 'mais', 'quand', 'pendant que'],
                'direction': 'ltr'
            },
            'german': {
                'common_words': ['der', 'die', 'und', 'in', 'den', 'von', 'zu', 'das', 'mit', 'sich', 'des', 'auf', 'für', 'ist', 'im', 'dem', 'nicht', 'ein', 'eine', 'als', 'auch', 'es', 'an', 'werden', 'aus', 'er', 'hat', 'dass', 'sie', 'nach', 'wird', 'bei', 'einer', 'um', 'am', 'sind', 'noch', 'wie', 'einem', 'über', 'einen', 'so', 'zum', 'war', 'haben', 'nur', 'oder', 'aber', 'vor', 'zur', 'bis', 'mehr', 'durch', 'man', 'sein', 'wurde'],
                'sentence_endings': ['.', '!', '?'],
                'scene_transitions': ['inzwischen', 'plötzlich', 'dann', 'danach', 'später', 'jedoch', 'aber', 'wenn', 'während'],
                'direction': 'ltr'
            },
            'chinese': {
                'common_words': ['的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好', '自己', '这', '那', '他', '她', '它', '我们', '你们', '他们', '她们', '它们', '这个', '那个', '什么', '怎么', '为什么', '哪里', '什么时候', '谁'],
                'sentence_endings': ['。', '！', '？'],
                'scene_transitions': ['同时', '突然', '然后', '接着', '之后', '然而', '但是', '当', '虽然', '因为', '所以'],
                'direction': 'ltr'
            },
            'arabic': {
                'common_words': ['في', 'من', 'إلى', 'على', 'هذا', 'هذه', 'كان', 'كانت', 'يكون', 'تكون', 'مع', 'كما', 'لكن', 'و', 'أو', 'ثم', 'بعد', 'قبل', 'حيث', 'عند', 'كل', 'بعض', 'أول', 'ثان', 'ثالث', 'الذي', 'التي', 'الذين', 'اللواتي'],
                'sentence_endings': ['.', '!', '?'],
                'scene_transitions': ['في هذه الأثناء', 'فجأة', 'ثم', 'بعد ذلك', 'لاحقًا', 'ومع ذلك', 'لكن', 'عندما', 'بينما'],
                'direction': 'rtl'
            },
            'tamil': {
                'common_words': ['மற்றும்', 'ஒரு', 'அந்த', 'இந்த', 'அவர்', 'அவள்', 'அது', 'அவை', 'என்று', 'ஆகிய', 'போன்ற', 'மீது', 'கொண்டு', 'வரை', 'வரையில்', 'மூலம்', 'படி', 'காரணமாக', 'என்பதால்', 'ஆனால்', 'ஆகையால்', 'இருந்தார்', 'இருந்தாள்', 'இருந்தனர்'],
                'sentence_endings': ['.', '!', '?'],
                'scene_transitions': ['அதே சமயம்', 'திடீரென', 'பிறகு', 'அடுத்து', 'பின்னர்', 'எனினும்', 'ஆனால்', 'எப்போது', 'இருந்தாலும்'],
                'direction': 'ltr'
            },
            'telugu': {
                'common_words': ['మరియు', 'ఒక', 'ఆ', 'అన్ని', 'ఈ', 'అతను', 'ఆమె', 'అది', 'వారు', 'వారిని', 'అని', 'అని చెప్పారు', 'కారణంగా', 'ఫలితంగా', 'అయితే', 'కానీ', 'ఎందుకంటే', 'ఎప్పుడు', 'ఎక్కడ', 'ఎలా'],
                'sentence_endings': ['.', '!', '?'],
                'scene_transitions': ['అదే సమయంలో', 'అకస్మాత్తుగా', 'తరువాత', 'తర్వాత', 'ఆ తర్వాత', 'అయితే', 'కానీ', 'ఎప్పుడు', 'ఎప్పటికీ'],
                'direction': 'ltr'
            }
        }
        
        # Language-specific emotion keywords
        self.emotion_keywords_multilingual = {
            'english': {
                'happy': ['happy', 'joy', 'smile', 'laugh', 'excited', 'cheerful', 'delighted', 'glad'],
                'sad': ['sad', 'cry', 'tears', 'sorrow', 'grief', 'melancholy', 'depressed'],
                'angry': ['angry', 'furious', 'rage', 'mad', 'irritated', 'frustrated'],
                'fear': ['scared', 'afraid', 'terrified', 'frightened', 'panic', 'anxious'],
                'love': ['love', 'adore', 'cherish', 'affection', 'romantic', 'passionate']
            },
            'hindi': {
                'happy': ['खुश', 'खुशी', 'मुस्कान', 'हंसी', 'उत्साहित', 'प्रसन्न', 'आनंद'],
                'sad': ['दुखी', 'रोना', 'आंसू', 'दुख', 'शोक', 'उदासीन', 'उदास'],
                'angry': ['गुस्सा', 'क्रोध', 'नाराज', ' irritated', 'frustrated'],
                'fear': ['डर', 'डरा हुआ', 'भयभीत', 'घबराहट', 'चिंतित'],
                'love': ['प्यार', 'प्रेम', 'प्रेमी', 'प्रेमिका', 'आदर', 'स्नेह']
            },
            'spanish': {
                'happy': ['feliz', 'alegría', 'sonrisa', 'risa', 'emocionado', 'contento'],
                'sad': ['triste', 'llorar', 'lágrimas', 'tristeza', 'pena', 'melancolía'],
                'angry': ['enojado', 'furioso', 'rabia', 'molesto', 'irritado'],
                'fear': ['miedo', 'asustado', 'aterrorizado', 'pánico', 'ansioso'],
                'love': ['amor', 'adorar', 'querer', 'afecto', 'romántico']
            },
            'tamil': {
                'happy': ['சந்தோஷம்', 'மகிழ்ச்சி', 'புன்னம்', 'சிரிப்பு', 'உற்சாகம்'],
                'sad': ['சோகம்', 'கவலை', 'அழுகை', 'கண்ணீர்', 'துயர்'],
                'angry': ['கோபம்', 'கோபமாக', 'சினம்', 'கோபம்'],
                'fear': ['பயம்', 'பயந்து', 'அச்சம்', 'பதற்றம்'],
                'love': ['காதல்', 'அன்பு', 'நேசம்', 'பாசம்', 'அருவருத்தம்']
            },
            'telugu': {
                'happy': ['ఆనందం', 'సంతోషం', 'నవ్వి', 'నవ్వులు', '�ల్లాసం'],
                'sad': ['బాధ', 'దుఃఖం', 'ఏడుపు', 'కన్నీళ్లు', 'వేదన'],
                'angry': ['కోపం', 'కోపంగా', 'క్రోధం', 'సిగ్గెత్తిన'],
                'fear': ['భయం', 'భయపడి', 'భయానకం', 'ఆందోళన'],
                'love': ['ప్రేమ', 'అభిమానం', 'అనురాగం', 'వాత్సల్యం']
            }
        }
    
    def detect_language(self, text: str) -> str:
        """Detect the language of the input text"""
        text_lower = text.lower()
        language_scores = {}
        
        for lang, patterns in self.language_patterns.items():
            score = 0
            common_words = patterns['common_words']
            
            # Count common words
            for word in common_words:
                if word in text_lower:
                    score += 1
            
            # Check for language-specific characters
            if lang == 'hindi':
                if re.search(r'[\u0900-\u097F]', text):
                    score += 5
            elif lang == 'arabic':
                if re.search(r'[\u0600-\u06FF]', text):
                    score += 5
            elif lang == 'chinese':
                if re.search(r'[\u4E00-\u9FFF]', text):
                    score += 5
            elif lang == 'tamil':
                if re.search(r'[\u0B80-\u0BFF]', text):
                    score += 5
            elif lang == 'telugu':
                if re.search(r'[\u0C00-\u0C7F]', text):
                    score += 5
            
            # Check sentence endings
            for ending in patterns['sentence_endings']:
                if ending in text:
                    score += 2
            
            language_scores[lang] = score
        
        # Return language with highest score
        if max(language_scores.values()) == 0:
            return 'english'  # Default to English
        
        return max(language_scores, key=language_scores.get)
    
    def segment_scenes_multilingual(self, text: str, target_scenes: int = None, language: str = None) -> List[str]:
        """Segment scenes in the detected language"""
        if not language:
            language = self.detect_language(text)
        
        patterns = self.language_patterns.get(language, self.language_patterns['english'])
        
        # Split by language-specific sentence endings
        sentence_pattern = '[' + re.escape(''.join(patterns['sentence_endings'])) + ']+'
        sentences = [s.strip() for s in re.split(sentence_pattern, text) if s.strip()]
        
        if not sentences:
            return []
        
        # If target_scenes is specified, adjust
        if target_scenes:
            return self._adjust_scene_count_multilingual(sentences, target_scenes, language)
        
        return sentences
    
    def _adjust_scene_count_multilingual(self, scenes: List[str], target: int, language: str) -> List[str]:
        """Adjust scene count for multilingual content"""
        current_count = len(scenes)
        
        if current_count == target:
            return scenes
        elif current_count > target:
            # Combine scenes
            while len(scenes) > target:
                min_len = float('inf')
                combine_idx = 0
                
                for i in range(len(scenes) - 1):
                    combined_len = len(scenes[i]) + len(scenes[i + 1])
                    if combined_len < min_len:
                        min_len = combined_len
                        combine_idx = i
                
                patterns = self.language_patterns.get(language, self.language_patterns['english'])
                separator = patterns.get('sentence_endings', ['.'])[0]
                scenes[combine_idx] = scenes[combine_idx] + separator + ' ' + scenes[combine_idx + 1]
                scenes.pop(combine_idx + 1)
        else:
            # Expand scenes
            while len(scenes) < target:
                max_len = 0
                split_idx = 0
                
                for i, scene in enumerate(scenes):
                    if len(scene) > max_len:
                        max_len = len(scene)
                        split_idx = i
                
                # Create variation
                original = scenes[split_idx]
                variations = self._get_scene_variations(original, language)
                scenes.insert(split_idx + 1, random.choice(variations))
        
        return scenes
    
    def _get_scene_variations(self, scene: str, language: str) -> List[str]:
        """Get scene variations for expansion in different languages"""
        variations = {
            'english': [
                f"The scene continues: {scene.lower()}",
                f"Meanwhile, {scene.lower()}",
                f"In this moment, {scene.lower()}",
                f"The action unfolds: {scene.lower()}"
            ],
            'hindi': [
                f"दृश्य जारी है: {scene}",
                f"इस बीच, {scene}",
                f"इस क्षण में, {scene}",
                f"क्रिया विकसित होती है: {scene}"
            ],
            'spanish': [
                f"La escena continúa: {scene.lower()}",
                f"Mientras tanto, {scene.lower()}",
                f"En este momento, {scene.lower()}",
                f"La acción se desarrolla: {scene.lower()}"
            ],
            'tamil': [
                f"காட்சி தொடர்கிறது: {scene}",
                f"அதே நேரத்தில், {scene}",
                f"இந்த தருணத்தில், {scene}",
                f"செயல் விரிவடைகிறது: {scene}"
            ],
            'telugu': [
                f"సన్నివేశం కొనసాగుతోంది: {scene}",
                f"అదే సమయంలో, {scene}",
                f"ఈ క్షణంలో, {scene}",
                f"చర్య అభివృద్ధి చెందుతోంది: {scene}"
            ]
        }
        
        return variations.get(language, variations['english'])
    
    def detect_emotions_multilingual(self, text: str, language: str) -> List[str]:
        """Detect emotions in multilingual text"""
        text_lower = text.lower()
        emotion_keywords = self.emotion_keywords_multilingual.get(language, self.emotion_keywords_multilingual['english'])
        
        detected_emotions = []
        
        for emotion, keywords in emotion_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                detected_emotions.append((emotion, score))
        
        detected_emotions.sort(key=lambda x: x[1], reverse=True)
        return [emotion for emotion, _ in detected_emotions[:3]]
    
    def get_narration_template(self, language: str) -> Dict[str, str]:
        """Get narration templates for different languages"""
        templates = {
            'english': {
                'scene_intro': 'Scene {scene_number}',
                'shot_type': 'Shot Type: {shot}',
                'mood': 'Mood: {mood}',
                'characters': 'Characters: {characters}',
                'action': 'Action: {description}',
                'camera_movement': 'Camera Movement: {movement}',
                'lighting': 'Lighting: {lighting}'
            },
            'hindi': {
                'scene_intro': 'दृश्य {scene_number}',
                'shot_type': 'शॉट प्रकार: {shot}',
                'mood': 'मूड: {mood}',
                'characters': 'पात्र: {characters}',
                'action': 'क्रिया: {description}',
                'camera_movement': 'कैमरा गति: {movement}',
                'lighting': 'प्रकाश व्यवस्था: {lighting}'
            },
            'spanish': {
                'scene_intro': 'Escena {scene_number}',
                'shot_type': 'Tipo de Toma: {shot}',
                'mood': 'Estado de Ánimo: {mood}',
                'characters': 'Personajes: {characters}',
                'action': 'Acción: {description}',
                'camera_movement': 'Movimiento de Cámara: {movement}',
                'lighting': 'Iluminación: {lighting}'
            },
            'tamil': {
                'scene_intro': 'காட்சி {scene_number}',
                'shot_type': 'ஷாட் வகை: {shot}',
                'mood': 'மனநிலை: {mood}',
                'characters': 'கதாபாத்திரங்கள்: {characters}',
                'action': 'செயல்: {description}',
                'camera_movement': 'கேமரா அசைவு: {movement}',
                'lighting': 'ஒளி ஏற்பாடு: {lighting}'
            },
            'telugu': {
                'scene_intro': 'సన్నివేశం {scene_number}',
                'shot_type': 'షాట్ రకం: {shot}',
                'mood': 'మనోదశ: {mood}',
                'characters': 'పాత్రాలు: {characters}',
                'action': 'చర్య: {description}',
                'camera_movement': 'కెమెరా కదలిక: {movement}',
                'lighting': 'కాంతివ్యవస్థ: {lighting}'
            }
        }
        
        return templates.get(language, templates['english'])
    
    def format_scene_narration(self, scene_data: Dict, language: str) -> str:
        """Format scene narration in the specified language"""
        templates = self.get_narration_template(language)
        
        narration_parts = [
            templates['scene_intro'].format(scene_number=scene_data['scene']),
            templates['action'].format(description=scene_data['description']),
            templates['shot_type'].format(shot=scene_data.get('camera', 'Medium Shot')),
            templates['mood'].format(mood=scene_data.get('mood', 'Neutral')),
        ]
        
        if scene_data.get('characters'):
            narration_parts.append(templates['characters'].format(characters=', '.join(scene_data['characters'])))
        
        if scene_data.get('movement'):
            narration_parts.append(templates['camera_movement'].format(movement=scene_data['movement']))
        
        if scene_data.get('lighting'):
            narration_parts.append(templates['lighting'].format(lighting=scene_data['lighting']))
        
        return '\n'.join(narration_parts)

import random
