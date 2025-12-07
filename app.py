import os
import io
from flask import Flask, request, render_template, send_file
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 

FONT_PATH = "arial.ttf" 

def generate_meme(image_file, top_text, bottom_text):
    """
    Generira meme: Naloži sliko, doda tekst in jo shrani v BytesIO objekt.
    """
    try:
        image = Image.open(image_file)
    except Exception as e:
        print(f"Napaka pri odpiranju slike: {e}")
        return None

    draw = ImageDraw.Draw(image)
    width, height = image.size
    
    font_size = int(width / 12)
    try:
        font = ImageFont.truetype(FONT_PATH, font_size)
    except IOError:
        print(f"Opozorilo: Pisava '{FONT_PATH}' ni najdena. Uporaba privzete pisave.")
        font = ImageFont.load_default()
        
    def draw_text_with_outline(position, text, font, fill_color="white", outline_color="black"):
        """Nariše tekst s črno obrobo za boljši meme videz."""
        x, y = position
        stroke_width = int(font_size / 20) 
        
        for adj_x in range(-stroke_width, stroke_width + 1):
            for adj_y in range(-stroke_width, stroke_width + 1):
                if adj_x != 0 or adj_y != 0:
                    draw.text((x + adj_x, y + adj_y), text, font=font, fill=outline_color, anchor="mm")

        draw.text(position, text, font=font, fill=fill_color, anchor="mm")

    top_pos = (width / 2, height * 0.1)
    draw_text_with_outline(top_pos, top_text.upper(), font)

    bottom_pos = (width / 2, height * 0.9)
    draw_text_with_outline(bottom_pos, bottom_text.upper(), font)

    img_io = io.BytesIO()
    image.save(img_io, 'JPEG', quality=90)
    img_io.seek(0)
    
    return img_io

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'image' not in request.files:
            return "Manjka slika", 400
        
        image_file = request.files['image']
        top_text = request.form.get('top_text', '')
        bottom_text = request.form.get('bottom_text', '')

        if image_file.filename == '':
            return "Manjka slika", 400

        meme_stream = generate_meme(image_file.stream, top_text, bottom_text)

        if meme_stream:
            return send_file(meme_stream, mimetype='image/jpeg', as_attachment=False)
        else:
            return "Napaka pri obdelavi slike.", 500

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=os.environ.get('PORT', 5000))