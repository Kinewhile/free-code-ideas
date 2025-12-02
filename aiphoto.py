import gradio as gr

def greet(name, age):
    return f"Hello {name}, you are {age} years old!"

demo = gr.Interface(
    fn=greet, 
    inputs=["text", "number"], 
    outputs="text"
)
demo.launch()
