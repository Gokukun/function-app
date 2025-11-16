import gradio as gr
import inspect
import functions as fn  


function_names = [f for f in dir(fn) if not f.startswith("_")]



function_interfaces = {}

import traceback

def safe_wrapper(func):
    def wrapped(*args):
        try:
            fixed_args = []
            for a in args:
                
                if isinstance(a, str) and a.strip().isdigit():
                    fixed_args.append(int(a.strip()))
                else:
                    fixed_args.append(a)

            result = func(*fixed_args)
            return str(result)

        except Exception as e:
            return "Error:\n" + traceback.format_exc()

    return wrapped


for name in function_names:
    func = getattr(fn, name)

    sig = inspect.signature(func)
    inputs = []

    for param in sig.parameters.values():
        if param.annotation == int:
            inputs.append(gr.Number(label=param.name))
        else:
            inputs.append(gr.Textbox(label=param.name, lines=1))

    outputs = gr.Textbox(label="Output", lines=8)

   
    function_interfaces[name] = gr.Interface(
        fn=safe_wrapper(func),
        inputs=inputs,
        outputs=outputs,
        title=name
    )




def get_logic(func_name):
    source = inspect.getsource(getattr(fn, func_name))
    return source



custom_css = """
:root {
    --bg-color: #1f242d;
    --second-bg-color: #323946;
    --text-color: #fff;
    --main-color: #754ef9;
}

/* Background */
body, .gradio-container {
    background-color: var(--bg-color) !important;
    color: var(--text-color) !important;
}

/* Text */
label, p, h1, h2, h3, h4, h5 {
    color: var(--text-color) !important;
}

/* Inputs */
input, textarea, select {
    background-color: var(--second-bg-color) !important;
    color: var(--text-color) !important;
    border: 2px solid var(--main-color) !important;
    border-radius: 8px !important;
}

/* Dropdown */
.gradio-dropdown {
    background-color: var(--second-bg-color) !important;
    color: var(--text-color) !important;
   
}

/* Buttons */
button {
    background-color: var(--main-color) !important;
    color: var(--bg-color) !important;
    font-weight: bold !important;
    border-radius: 8px !important;
    box-shadow: 0 0 9px var(--main-color) !important;
    transition: 0.3s ease-in-out !important;
}

button:hover {
    background-color: #927dcf !important;
    color: var(--text-color) !important;
    box-shadow: 0 0 0px !important;
}

/* Code block */
.gradio-code {
    background-color: #000 !important;
    color: var(--main-color) !important;
    border: 2px solid var(--main-color) !important;
    border-radius: 10px !important;
}
"""



with gr.Blocks(theme="soft", css=custom_css, title="Function Search App") as demo:

    gr.Markdown("<h3 style='color:#fff;'>🔍 Function Search App</h3>")

    search = gr.Dropdown(
        choices=function_names,
        label="Search Function",
        allow_custom_value=False
    )

    status = gr.Markdown("")

    blocks = {}

    for name, interface in function_interfaces.items():
        with gr.Column(visible=False) as col:

            
            interface.render()

            
            btn = gr.Button("📜 Show Logic")
            logic = gr.Code(label="Function Code", language="python")

            
            btn.click(lambda x=name: get_logic(x), outputs=logic)

        blocks[name] = col

    
    def show_block(selected):
        updates = [gr.update(visible=(name == selected)) for name in blocks]
        return (f" Showing: **{selected}**", *updates)

    search.change(fn=show_block, inputs=search, outputs=[status] + list(blocks.values()))


demo.launch()
