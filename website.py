from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

languages={'afrikaans': 'af', 'albanian': 'sq', 'amharic': 'am', 'arabic': 'ar', 
           'armenian': 'hy', 'assamese': 'as', 'aymara': 'ay', 'azerbaijani': 'az', 
           'bambara': 'bm', 'basque': 'eu', 'belarusian': 'be', 'bengali': 'bn', 
           'bhojpuri': 'bho', 'bosnian': 'bs', 'bulgarian': 'bg', 'catalan': 'ca', 
           'cebuano': 'ceb', 'chichewa': 'ny', 'chinese (simplified)': 'zh-CN', 
           'chinese (traditional)': 'zh-TW', 'corsican': 'co', 'croatian': 'hr', 
           'czech': 'cs', 'danish': 'da', 'dhivehi': 'dv', 'dogri': 'doi', 'dutch': 'nl', 
           'english': 'en', 'esperanto': 'eo', 'estonian': 'et', 'ewe': 'ee', 
           'filipino': 'tl', 'finnish': 'fi', 'french': 'fr', 'frisian': 'fy', 
           'galician': 'gl', 'georgian': 'ka', 'german': 'de', 'greek': 'el', 
           'guarani': 'gn', 'gujarati': 'gu', 'haitian creole': 'ht', 'hausa': 'ha', 
           'hawaiian': 'haw', 'hebrew': 'iw', 'hindi': 'hi', 'hmong': 'hmn', 
           'hungarian': 'hu', 'icelandic': 'is', 'igbo': 'ig', 'ilocano': 'ilo', 
           'indonesian': 'id', 'irish': 'ga', 'italian': 'it', 'japanese': 'ja', 
           'javanese': 'jw', 'kannada': 'kn', 'kazakh': 'kk', 'khmer': 'km', 
           'kinyarwanda': 'rw', 'konkani': 'gom', 'korean': 'ko', 'krio': 'kri', 
           'kurdish (kurmanji)': 'ku', 'kurdish (sorani)': 'ckb', 'kyrgyz': 'ky', 
           'lao': 'lo', 'latin': 'la', 'latvian': 'lv', 'lingala': 'ln', 
           'lithuanian': 'lt', 'luganda': 'lg', 'luxembourgish': 'lb', 'macedonian': 'mk', 
           'maithili': 'mai', 'malagasy': 'mg', 'malay': 'ms', 'malayalam': 'ml', 
           'maltese': 'mt', 'maori': 'mi', 'marathi': 'mr', 'meiteilon (manipuri)': 'mni-Mtei', 
           'mizo': 'lus', 'mongolian': 'mn', 'myanmar': 'my', 'nepali': 'ne', 
           'norwegian': 'no', 'odia (oriya)': 'or', 'oromo': 'om', 'pashto': 'ps', 
           'persian': 'fa', 'polish': 'pl', 'portuguese': 'pt', 'punjabi': 'pa', 
           'quechua': 'qu', 'romanian': 'ro', 'russian': 'ru', 'samoan': 'sm', 
           'sanskrit': 'sa', 'scots gaelic': 'gd', 'sepedi': 'nso', 'serbian': 'sr', 
           'sesotho': 'st', 'shona': 'sn', 'sindhi': 'sd', 'sinhala': 'si', 'slovak': 'sk', 
           'slovenian': 'sl', 'somali': 'so', 'spanish': 'es', 'sundanese': 'su', 
           'swahili': 'sw', 'swedish': 'sv', 'tajik': 'tg', 'tamil': 'ta', 'tatar': 'tt', 
           'telugu': 'te', 'thai': 'th', 'tigrinya': 'ti', 'tsonga': 'ts', 'turkish': 'tr', 
           'turkmen': 'tk', 'twi': 'ak', 'ukrainian': 'uk', 'urdu': 'ur', 'uyghur': 'ug', 
           'uzbek': 'uz', 'vietnamese': 'vi', 'welsh': 'cy', 'xhosa': 'xh', 'yiddish': 'yi', 
           'yoruba': 'yo', 'zulu': 'zu'}

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""

    if request.method == "POST":
        text = request.form["text"]
        src_lang = request.form["src_lang"]
        dest_lang = request.form["dest_lang"]

        try:
            translated_text = GoogleTranslator(source=src_lang, target=dest_lang).translate(text)
        except Exception as e:
            translated_text = "Error occurred: " + str(e)

    return render_template("index.html",languages=languages, translated_text=translated_text)

if __name__ == "__main__":
    app.run(debug=True)