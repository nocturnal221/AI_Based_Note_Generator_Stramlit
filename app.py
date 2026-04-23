import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image

#title
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and quizes")

st.divider()

#sidebar
with st.sidebar:
    st.header("Controls")

    #images
    images = st.file_uploader("Upload the photos of your note",
                     type=['jpg', 'jpeg','png'],
                     accept_multiple_files=True
                     )
    
    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        
        else:
            st.subheader("Your uploaded images: ")
            col = st.columns(len(images))

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty
    selected_option = st.selectbox(
        "Enter the difficulty of your quiz: ",
        ("Easy", "Medium", "Hard"),
        index= None
    )

    if selected_option:
        st.markdown(f"You selected **{selected_option}** as difficulty for your quiz")
    
    else:
        st.error("You must select a difficulty")

    pressed = st.button("Click the button to initiate AI", type='primary')


if pressed:
    if not images:
        st.error("You must upload 1 image")
    
    if not selected_option:
        st.error("You must select a difficulty")
    
    if images and selected_option:

        #note

        with st.container(border=True):
            st.subheader("Your note")

            with st.spinner("AI is writing notes for you."):
                generated_notes = note_generator(pil_images)
                st.markdown(note_generator(pil_images))
                #clearing the markdown
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")


        #audio transcript
        with st.container(border=True):
            st.subheader("Your Audio")

            with st.spinner("AI is generating voice for you"):
                audio_transcription = audio_transcription(generated_notes)
                st.audio(audio_transcription)


        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) Difficulty")

            with st.spinner("AI is generating your quiz. "):
                quizzes = quiz_generator(pil_images,selected_option)
                st.markdown(quizzes)
