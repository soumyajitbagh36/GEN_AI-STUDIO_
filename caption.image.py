import streamlit as st
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

# 1. Set up Streamlit Page Configuration
st.set_page_config(page_title="AI Image Captioner", layout="centered")

st.title("📸 AI Image Caption Generator")
st.write("Upload an image, and a vision-language model (BLIP) will describe it for you!")

# 2. Load the Model & Processor (Cached so it only runs once)
@st.cache_resource
def load_model():
    # Use GPU if available, otherwise fallback to CPU
    device = "cuda" if torch.cuda.is_available() else "cpu"
    
    # Load BLIP Processor and Model
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device)
    
    return processor, model, device

with st.spinner("Loading AI Model (this might take a minute on the first run)..."):
    processor, model, device = load_model()

# 3. File Uploader UI Widget
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Open and display the uploaded image
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_column_width=True)
    
    # Generate Caption Button
    if st.button("Generate Caption", type="primary"):
        with st.spinner("Analyzing image and generating caption..."):
            # Preprocess the image
            inputs = processor(images=image, return_tensors="pt").to(device)
            
            # Generate the token sequence
            # max_new_tokens controls how long the descriptive sentence can be
            output_tokens = model.generate(**inputs, max_new_tokens=50)
            
            # Decode the output tokens into readable text
            caption = processor.decode(output_tokens[0], skip_special_tokens=True)
            
            # Display the result in a clean box
            st.success("🎉 Caption Generated!")
            st.subheader(f"**Description:** _{caption.capitalize()}_")