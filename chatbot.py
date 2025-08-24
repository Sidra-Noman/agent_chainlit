
import chainlit as cl
from main import agent
from agents import Runner
from main import config

@cl.on_chat_start
async def handle_start():
      cl.user_session.set("history",[])
      await cl.Message("Hello from Sidra Noman How Can i help you?").send()

@cl.on_message
async def handle_message(message: cl.Message):
      
      history = cl.user_session.get("history")

    #   User history
      history.append({"role":"user", "content":message.content})
      result = await Runner.run(
            agent,
            input=history,
            run_config=config
      )
    #   Agent's history
      history.append({"role":"assistant","content": result.final_output})
      cl.user_session.set("history",history)
      await cl.Message(content=result.final_output).send()
        

