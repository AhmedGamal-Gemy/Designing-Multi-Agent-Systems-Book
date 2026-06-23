from main import poet, critic, orchestrator
import asyncio


# Test the poet
async def test_poet():

    response = await poet.run("Write a haiku about cherry blossoms in spring")
    print(f"Poet says {response}")


# asyncio.run(test_poet())


# Test the critic

async def test_critic():    
    haiku = ("Cherry blossoms fall\n"             
             "Petals dancing in spring breeze\n"
            "Nature's gentle song")    
    
    response = await critic.run(f"Please critique this haiku: {haiku}")
    print(f"Poet says {response}")

print()
# asyncio.run(test_critic())


# Run orchestration
async def run_orchestration():    
    task = "Write a haiku about cherry blossoms in spring"     
    stream = orchestrator.run_stream(task)    
    async for message in stream:        
        print(f"{message}")
        
        
asyncio.run(run_orchestration())
