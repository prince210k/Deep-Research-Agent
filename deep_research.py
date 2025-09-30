import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManager
from clarifier_agent import ClarifierAgent

load_dotenv(override=True)

async def run(query: str, state: dict):
    if state.get("awaiting_clarification", False):
        clarified_query = state["original_query"] + " | Extra details: " + query
        state["awaiting_clarification"] = False
        state["original_query"] = None

        manager = ResearchManager()
        response = ""
        async for chunk in manager.run(clarified_query):
            response += chunk
        return response, state

    clarifier = ClarifierAgent()
    questions = await clarifier.ask_questions(query)
    if questions:
        state["awaiting_clarification"] = True
        state["original_query"] = query
        clarifying_msg = (
            f"**Clarifying Questions:**\n" +
            "\n".join(f"- {q}" for q in questions) +
            "\n\nPlease provide more details below."
        )
        return clarifying_msg, state

    manager = ResearchManager()
    response = ""
    async for chunk in manager.run(query):
        response += chunk
    return response, state


with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
    gr.Markdown("# Deep Research Agent")

    query_textbox = gr.Textbox(label="Your query")
    run_button = gr.Button("Run", variant="primary")
    report = gr.Markdown(label="Report")

    state = gr.State({"awaiting_clarification": False, "original_query": None})

    run_button.click(fn=run, inputs=[query_textbox, state], outputs=[report, state])
    query_textbox.submit(fn=run, inputs=[query_textbox, state], outputs=[report, state])

ui.launch(inbrowser=True)
