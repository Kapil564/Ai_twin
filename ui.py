import gradio as gr
from main import run_twin

def twin_interface(user_message):
    result = run_twin(user_message)
    return result["text"], result["audio"], result["video"]

with gr.Blocks(title="My AI Twin") as demo:
    gr.Markdown("## 🤖 My AI Twin")
    
    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(label="Talk to your twin", placeholder="Say something...")
            submit_btn = gr.Button("Send", variant="primary")
        
        with gr.Column():
            text_output = gr.Textbox(label="Twin's Response")
            audio_output = gr.Audio(label="Voice")
            video_output = gr.Video(label="Animated Twin")
    
    submit_btn.click(
        fn=twin_interface,
        inputs=text_input,
        outputs=[text_output, audio_output, video_output]
    )

if __name__ == "__main__":
    demo.launch()