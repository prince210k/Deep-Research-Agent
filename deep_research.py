import gradio as gr 
from dotenv import load_dotenv
from research_manager import ResearchManager 
from clarifier_agent import ClarifierAgent

load_dotenv(override=True)

async def run(query: str):
    clarifier = ClarifierAgent()
    questions = await clarifier.ask_questions(query)
    if questions:
        yield f"**Clarifying Questions:**\n" + "\n".join(f"- {q}" for q in questions) + "\n\nPlease provide more details in your query."
        return
    manager = ResearchManager()
    async for chunk in manager.run(query):
        yield chunk 

with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
    gr.Markdown("# Deep Research Agent")
    gr.Markdown("Clarifies queries, performs searches, generates reports, and sends emails.")
    query_textbox = gr.Textbox(label="What topic would you like to research?", placeholder="E.g., AI in healthcare")
    run_button = gr.Button("Run", variant="primary")
    report = gr.Markdown(label="Report")
    
    run_button.click(fn=run, inputs=query_textbox, outputs=report)
    query_textbox.submit(fn=run, inputs=query_textbox, outputs=report)


ui.launch(inbrowser=True)