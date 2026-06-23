Designing Multi-Agent Systems
by Victor Dibia

[💬] Table of Contents
[6/23/2026 8:44:40 AM]
Decision Framework: Use multi-agent approaches when tasks are complex, require diverse expertise, involve dynamic environments, or benefit from adaptation. Avoid them for simple, deterministic tasks with minimal expertise diversity or static environments.

Current Opportunity: Multiple factors make this an opportune time for multi-agent system development: advances in generative AI reasoning capabilities providing the foundation for autonomous agents, economic value through time arbitrage (agents cost $1-2 vs $30-100 human time), self-improving systems that benefit from AI model advances without re-engineering, opportunities to address previously unautomatable tacit knowledge tasks, increasing demand for reliable automation, platform economics enabling "everything app" integration value, and the need for ethical AI deployment frameworks.

Note :- SUMMARYYYYY (part2)

also this chapter gave me food for thought i guess mainly about inspect. i think inspect is the most complex level mentioned which will need multi agent system. and also there's the possiblilty of skills and self expanding agents

[💬] Table of Contents
[6/23/2026 8:44:17 AM]
1.9 Summary

In summary, here are the key takeaways from this chapter:

The Complexity Challenge: Generative AI models excel at many tasks but face limitations as complexity increases. Tasks requiring reasoning, planning, and action beyond text generation need agents - systems that combine models with tools and can take actions in the world.

Agent Definition and Components: Agents are entities that can reason (synthesize information using logic), act (take concrete actions using tools), communicate (exchange information effectively), and adapt (modify approaches based on feedback). These capabilities are enabled by three core components working together: a model (reasoning engine, typically an LLM), tools (enable action-taking), and memory (short-term for immediate tasks, long-term for accumulated knowledge and experiences).

Complex Task Characteristics: Multi-agent systems are most beneficial for tasks exhibiting four key characteristics: requiring planning (multi-step decomposition), needing diverse expertise (specialized knowledge domains), involving extensive context (large amounts of information), and requiring adaptive solutions (dynamic environments where solutions emerge iteratively).

Note :- SUMMARYYYYYY

[💬] Table of Contents
[6/22/2026 8:17:46 AM]
Multi-Agent Workflows (Defined Orchestration)

Note :- there's a burning question here.

then what the use of frameworks other than organization and abstraction of code ?

okay searched about it and i'm somehow correct. in this approach the frameworks allows us to simply don't reninvent the wheel i guess

[🖊] Table of Contents
[6/22/2026 8:11:03 AM]
how

[💬] Table of Contents
[6/22/2026 8:09:34 AM]
This encompasses two main aspects - how they share information, and who controls the flow of execution (the order in which they act).

Note :- ok ok ok. orchestration mainly includes two main things HOW they share information and WHO control the flow

[💬] Table of Contents
[6/22/2026 8:07:23 AM]
multi-agent systems can be organized through two distinct approaches.

Note :- important image here.

multi agent orchestration approaches fell under two general trees :

workflow ( or graph like langgraph ) and autonomous ( or ai driven )

[🖊] Table of Contents
[6/22/2026 8:04:20 AM]
Conversational Programming

[💬] Table of Contents
[6/22/2026 8:02:36 AM]
Long-Term Memory

Note :- i think this is the concept behind skills md files ?

also i thought about add this to inspect to make it improve over time i guess

[💬] Table of Contents
[6/22/2026 8:00:44 AM]
Short-Term Memory

Note :- that's what inspect is using ( without any kind of compression

[💬] Table of Contents
[6/22/2026 7:59:56 AM]
For agents to effectively perform tasks and improve over time, they need memory—the ability to recall and reuse information from past interactions. This enables agents to learn from experience and apply lessons to future tasks.

Note :- inspect have memory for the current session but thinking about this more i didn't use any kind of compression or something right ?

food for thought and some glaring weakness i didn't think about it until now

[🖊] Table of Contents
[6/21/2026 8:18:15 AM]
Complex tasks exhibit four key characteristics that make them suitable for multi-agent systems: Planning (requiring multiple steps and strategic thinking), Diverse Expertise (needing specialized knowledge across different domains), Extensive Context (processing large amounts of information), and Adaptive Solutions (where solutions emerge from multiple attempts).

[🖊] Table of Contents
[6/21/2026 8:05:22 AM]
The practice of creating sequences that increase the likelihood of successfully completing a task is known as prompt engineering

[💬] Table of Contents
[6/21/2026 8:03:19 AM]
early efforts focused on framing multiple tasks as sequence prediction problems.

Note :- I guess this is very important.
now and early efforts were different paradigms entirely.

the early efforts just focus on the sequence of words

now the focus on workflows and processes

[🖊] Table of Contents
[6/21/2026 7:54:47 AM]
Large Multimodal Models (LMMs)

[🖊] Table of Contents
[6/21/2026 7:54:26 AM]
Image Generation Models (IGMs)

[💬] Table of Contents
[6/20/2026 2:46:43 PM]
as tasks become more complex —those that are long-running, involve multiple steps, require consideration of various perspectives, and necessitate exploration of a dynamic solution space

Note :- How tasks became MORE complex.

[💬] Table of Contents
[6/20/2026 2:44:06 PM]
A recent report states that 75% of knowledge workers are already using AI in the workplace today (Microsoft AI Blog 2024), and a rising number of startups are building applications that leverage these models to solve real-world problems.

Note :- Interesting percentage.
I didn't think that in 2024 75% of ALL knowledge workers are already using AI!!!!!

[💬] Table of Contents
[6/20/2026 2:31:00 PM]
the many conversations we had on MCP, A2A greatly informed how I have written about protocols for distributed agents in chapter Chapter 12.

Note :- Interesting staff this mcp and A2A gotta search about them

══════════════════════════════════════════════════════════════════════════════════════════════════
