import streamlit as st
import cv2
import base64
import plotly.express as px
from PIL import Image
import time
import os
import pyttsx3
import speech_recognition as sr
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()

st.sidebar.title('Sign Language Detection')
st.sidebar.subheader('-Parameter')

@st.cache_data()
def image_resize(image, width=None, height=None, inter=cv2.INTER_AREA):
    dim = None
    (h, w) = image.shape[:2]

    if width is None and height is None:
        return image

    if width is None:
        r = height / float(h)
        dim = (int(w * r), height)
    else:
        r = width / float(w)
        dim = (width, int(h * r))

    resized = cv2.resize(image, dim, interpolation=inter)
    return resized

# Dictionary to map model output to sign language characters
labels_dict = {i: chr(65 + i) for i in range(26)}

# Function to correct text using Generative AI
def correct_text(text, asl_gif):
    try:
        API_KEY = os.getenv("GEMINI_API_KEY")
    except KeyError:
        st.error("Gemini API key not set in Streamlit secrets.")
        return text
    print("Original text:", text)
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(
        f"Correct the spelling mistakes in the given sentence and give me only the corrected sentence, Also refer to these {asl_gif} inputs, and if the user input is similar, choose the most likely interpretation. The sentence is given: {text}. strictly don't use any of the punctuations in the output and give me only the corrected sentence without any additional text or explanation."
    )
    print("generated response:", response.text.strip())
    return response.text.strip()

def ASL_Assist():
    df = px.data.iris()

    @st.cache_data
    def get_img_as_base64(file):
        with open(file, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()

    # Relative path for image
    img = get_img_as_base64("image2.jpg")

    # Style definitions for background and scrollable containers
    page_bg_img = f"""
    <style>
    [data-testid="stAppViewContainer"] > .main {{
        background-image: url("https://images.unsplash.com/photo-1501426026826-31c667bdf23d");
        background-size: 180%;
        background-position: top left;
        background-repeat: no-repeat;
        background-attachment: local;
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background-image: url("data:image/png;base64,{img}");
        background-size: 38%;  
        background-position: center-right;
        background-repeat: no-repeat;
        background-attachment: fixed;
        height: 100vh;  
    }}

    [data-testid="stHeader"] {{
        background: rgba(0,0,0,0);
    }}

    [data-testid="stToolbar"] {{
        right: 2rem;
    }}

    .scroll-container {{
        display: flex;
        overflow-x: auto;
        padding: 10px;
    }}

    .scroll-container::-webkit-scrollbar {{
        height: 8px;
    }}

    .scroll-container::-webkit-scrollbar-thumb {{
        background-color: #888;
        border-radius: 10px;
    }}

    .scroll-container::-webkit-scrollbar-thumb:hover {{
        background-color: #555;
    }}

    .video-container {{
        flex: 0 0 auto;
        width: 300px;
        margin-right: 10px;
    }}

    .image-tutorial-container {{
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
    }}

    .image-container {{
        width: 150px;
        margin: 10px;
        text-align: center;
    }}
    </style>
    """

    st.markdown(page_bg_img, unsafe_allow_html=True)
    st.markdown('<h2 style="color:Black;">Welcome !!!</h2>', unsafe_allow_html=True)
    st.sidebar.header("Configuration")

    with st.container():
        st.markdown('<h1 style="color: #4CAF50;">American Sign Language Tutorials</h1>', unsafe_allow_html=True)
        
        st.markdown(
            """
            <div style="color: #555555; font-size: 16px;">
            Learn to communicate in American Sign Language (ASL) with our comprehensive tutorials. Whether you're a beginner or looking to enhance your skills, our lessons cover everything from basic alphabets and numbers to advanced conversational signs. Each tutorial is designed with clear, step-by-step video demonstrations, ensuring you grasp the hand shapes, facial expressions, and gestures that form the foundation of ASL. Start your journey towards effective and inclusive communication today!
            </div>
            """, 
            unsafe_allow_html=True)

        # Horizontal scrollable container with videos
        st.markdown("""
        <div class="scroll-container">
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/6w1ZDaE-whc"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/4Ll3OtqAzyw"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/gXtdsO_6RQY"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/4QOuEOi_KsY"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/J5H_HDSipbY"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/mgLolQA1AZI"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/S4phzFQKzAc"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/e48sS09jl8U"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/fDV9Al8Fgjk"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/eZtBJbdrJSg"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/y9Rj_X0IsKY"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/qkOwJoLhDu0"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/RZQTVnzMx4U"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/NIlxNbYrwe0"></iframe>
            </div>
            <div class="video-container">
                <iframe width="100%" height="200" src="https://www.youtube.com/embed/s2eiD3PuyNE"></iframe>
            </div>
                    
        </div>
        """, unsafe_allow_html=True)

        st.header("Picture Tutorials")

        # Dynamically generate images and meanings
        images_and_meanings = [
            {"file": os.path.join("images", f"{chr(97 + i)}.png"), "meaning": chr(65 + i)} for i in range(26)
        ]

        image_width = 200
        spacing = 20
        font_size = 40

        image_columns = st.columns(3)

        for index, item in enumerate(images_and_meanings):
            try:
                img = Image.open(item["file"])
                img = img.resize((image_width, int(img.height * image_width / img.width)))
                print(f"Displaying image: {item['file']} with meaning: {item['meaning']}")
                
                with image_columns[index % 3]:
                    st.image(img, caption="")
                    st.write(f"<p style='font-size: {font_size}px; text-align: center; color:black;'>{item['meaning']}</p>", unsafe_allow_html=True)
                    st.write(f"<div style='height: {spacing}px;'></div>", unsafe_allow_html=True)
            except FileNotFoundError:
                st.warning(f"Image not found: {item['file']}")

def display_sign_language_gifs():
    
    @st.cache_data
    def get_img_as_base64(file):
        with open(file, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    
    img = get_img_as_base64("image2.jpg")

    page_bg_img = f"""
    <style>
    [data-testid="stAppViewContainer"] > .main {{
        background-image: url("https://images.unsplash.com/photo-1501426026826-31c667bdf23d");
        background-size: 180%;
        background-position: top left;
        background-repeat: no-repeat;
        background-attachment: local;
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background-image: url("data:image/png;base64,{img}");
        background-size: 38%;  
        background-position: center-right;
        background-repeat: no-repeat;
        background-attachment: fixed;
        height: 100vh;  
    }}

    [data-testid="stHeader"] {{
        background: rgba(0,0,0,0);
    }}

    [data-testid="stToolbar"] {{
        right: 2rem;
    }}
    </style>
    """
    
    st.markdown(page_bg_img, unsafe_allow_html=True)
    
    st.markdown('<h4 style="color:black;">Sign Language Recognition with Voice Commands</h4>', unsafe_allow_html=True)
    
    input_type = st.sidebar.radio("Choose input type:", ("Text", "Voice"))

    def display_images(text):
        img_dir = "images" 
        gif_dir = "ASL_Gifs"
        image_pos = st.empty()
        
        asl_gif = [
            'address', 'do you want something to drink', 'june', 'sign language interpreter', 'do you watch tv', 'karnataka',
            'sit down','ahemdabad', 'dont worry', 'kerala', 'stand up', 'all', 'any questions','are you angry', 'are you busy',
            'flower is beautiful', 'lets go for lunch', 'temple', 'are you hungry', 'good afternoon', 'mango', 'there was traffic jam',
            'assam', 'good morning', 'may', 'thursday', 'august', 'good question', 'mile', 'toilet', 'banana', 'grapes',
            'mumbai', 'tuesday', 'banaras', 'hello', 'nagpur', 'usa', 'banglore', 'hindu', 'nice to meet you', 'village',
            'be careful', 'hyderabad', 'open the door', 'wednesday', 'bridge', 'i am a clerk', 'pakistan', 'what are you doing',
            'cat', 'i am fine', 'please call me later', 'what is the problem', 'christmas', 'i am sorry', 'please wait for sometime',
            "what is today's date", 'church', 'i am thinking', 'police station', 'what is your father do', 'cilinic', 'i am tired',
            'post office', 'what is your mobile number', 'i go to a theatre', 'pune', 'what is your name', 'dasara', 'i had to say something but i forgot',
            'punjab', 'whats up', 'december', 'i like pink colour', 'saturday', 'where is the bathroom', 'do you have money', 'job',
            'did you finish homework', 'i love to shop', 'shall i help you', 'where is the police station',  'shall we go together tommorow',
            'july', 'shop', 'you are wrong'
        ]
        
        text = correct_text(text, asl_gif)

        text = text.lower()
        sentences = [sentence.strip() for sentence in text.split('.') if sentence.strip()]

        for sentence in sentences:
            for phrase in asl_gif:
                if phrase in sentence:
                    gif_path = os.path.join(gif_dir, f"{phrase}.gif")
                    if os.path.exists(gif_path):
                        st.write(f"Displaying: {sentence}")
                        image_pos.image(gif_path)
                        time.sleep(6)
                        image_pos.empty()
                        break
            else:
                words = sentence.split()
                for word_idx, word in enumerate(words):
                    cleaned_word = ''.join(c for c in word if c.isalpha()).lower()
                    for i in cleaned_word:
                        img_path = os.path.join(img_dir, f"{i}.png")
                        print(f"Looking for image: {img_path}")
                        if os.path.exists(img_path):
                            img = Image.open(img_path)
                            image_pos.image(img, width=500)
                            time.sleep(1)
                            image_pos.empty()
                            
                    if word_idx < len(words) - 1:
                        space_path = os.path.join(img_dir, "space.png")
                        if os.path.exists(space_path):
                            space_img = Image.open(space_path)
                            image_pos.image(space_img, width=500)
                            time.sleep(1)
                            image_pos.empty()

    if input_type == "Text":
        st.markdown('<p style="color:black;">Enter text:</p>',unsafe_allow_html=True)
        st.markdown('<p style="color:black;">Type here:</p>', unsafe_allow_html=True)
        input_text = st.text_area('', height=100)

        if st.button("Convert to Sign Language"):
            if input_text:
                display_images(input_text)
            else:
                st.write("Please enter some text.")

    elif input_type == "Voice":
        st.write("Listening for voice commands...")
        r = sr.Recognizer()
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)

        def speak_text(text):
            try:
                engine.say(text)
                engine.runAndWait()
            except RuntimeError:
                pass

        def func():
            while True:
                try:
                    with sr.Microphone() as source:
                        st.write("Listening...")
                        audio = r.listen(source)

                    st.write("Recognizing...")
                    text = r.recognize_google(audio).lower()
                    st.write(f"You said: {text}")

                    if text == 'stop':
                        speak_text("Exiting")
                        st.write("Exiting...")
                        break

                    display_images(text)

                    speak_text(f"You said: {text}")

                except sr.UnknownValueError:
                    st.write("Sorry, I did not understand that.")
                except sr.RequestError:
                    st.write("Sorry, my speech service is down.")

        func()

st.sidebar.title('Select Application')
app_mode = st.sidebar.selectbox('Choose the app mode', ['ASL Assist', 'Display Sign Language GIFs'])

if app_mode=='ASL Assist':
    ASL_Assist()
elif app_mode == 'Display Sign Language GIFs':
    display_sign_language_gifs()