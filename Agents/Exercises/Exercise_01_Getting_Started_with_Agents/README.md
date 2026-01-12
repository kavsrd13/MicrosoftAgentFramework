# Exercise 01: Getting Started with Microsoft Agent Framework

## Overview
In this exercise, you'll learn the fundamentals of the Microsoft Agent Framework by creating and running two simple agent applications. You'll explore basic agent creation and execution, then move on to understanding streaming responses.

**Estimated Time:** 30 minutes

## Learning Objectives
After completing this exercise, you'll be able to:
- Create an Azure OpenAI chat client
- Define agents with specific instructions
- Execute queries and receive responses
- Stream responses for real-time feedback
- Understand the difference between standard and streaming responses

## Prerequisites
- Python 3.8 or higher installed
- Access to Azure OpenAI services configured
- `.env` file with the following variables:
  ```
  AZURE_OPENAI_ENDPOINT=your_endpoint_here
  AZURE_OPENAI_DEPLOYMENT_NAME=your_model_name
  AZURE_OPENAI_API_KEY=your_api_key_here
  ```

## Exercise Structure

This exercise contains two Python scripts:
1. **basic_agent.py** - Learn basic agent creation and execution
2. **streaming_agent.py** - Explore streaming responses for better user experience

---

## Part 1: Basic Agent (basic_agent.py)

### What You'll Learn
- Creating an Azure OpenAI chat client
- Defining agents with instructions
- Running synchronous queries and receiving complete responses

### Script Overview
The basic agent script demonstrates the fundamental workflow:
1. Set up environment variables
2. Create an Azure OpenAI chat client
3. Create an agent with specific instructions
4. Execute queries and display results

### Key Concepts
- **Chat Client**: The interface to communicate with Azure OpenAI
- **Agent**: A configured assistant with specific instructions
- **Query Execution**: Sending a prompt and receiving a complete response

### Running the Script

1. Ensure your `.env` file is in the same directory as the scripts
2. Run the script:
   ```bash
   python basic_agent.py
   ```

### Expected Output
```
Creating Azure OpenAI chat client...
Using endpoint: https://your-endpoint.openai.azure.com/
Using deployment: your-model-name
✓ Chat client created successfully
Creating agent with instructions...
✓ Agent 'Joker' created successfully

Query: Tell me a joke about a pirate.

Agent Response:
------------------------------------------------------------
[Agent will provide a pirate-themed joke here]
------------------------------------------------------------

Query: Tell me a programming joke.

Agent Response:
------------------------------------------------------------
[Agent will provide a programming-themed joke here]
------------------------------------------------------------
```

### Try It Yourself
Modify the script to:
- Change the agent's instructions to something different (e.g., "You are a helpful Python programming tutor")
- Add more queries to test the agent
- Change the agent name

---

## Part 2: Streaming Agent (streaming_agent.py)

### What You'll Learn
- Creating agents that stream responses
- Processing streamed content in real-time
- Collecting streaming chunks for further processing

### Script Overview
The streaming agent script demonstrates advanced features:
1. Create a chat client and agent (similar to Part 1)
2. Stream responses as they're being generated
3. Display streaming output in real-time
4. Collect chunks for processing

### Key Concepts
- **Streaming**: Responses arrive piece by piece, providing real-time feedback
- **Async Iteration**: Using `async for` loops to process streamed data
- **Chunk Collection**: Gathering stream pieces for post-processing

### Running the Script

1. Ensure your `.env` file is in the same directory as the scripts
2. Run the script:
   ```bash
   python streaming_agent.py
   ```

### Expected Output
```
Creating agent...
✓ Agent 'Joker' created successfully

Example 1: Basic Streaming Response
Query: Tell me a joke about a pirate.

Streaming response: [Real-time text appears here as it's generated]

Example 2: Streaming Longer Response
Query: Tell me a detailed story about a programmer who became a pirate. Make it funny and at least 200 words.

Streaming response:
[Long story streams in real-time, word by word]

Example 3: Collecting Stream Chunks
Query: Tell me three short jokes, each one sentence.

Collecting chunks: ...
Total chunks received: [number]

Complete response:
[All three jokes displayed here]
```

### Try It Yourself
Modify the script to:
- Change the queries to ask for different types of responses
- Count the number of chunks received and display statistics
- Add timing information to see how long streaming takes
- Modify the agent instructions

---

## Comparison: Basic vs Streaming

| Aspect | Basic Agent | Streaming Agent |
|--------|-------------|-----------------|
| **Response Type** | Complete response at once | Real-time, piece by piece |
| **User Experience** | Waits for full response | Immediate visual feedback |
| **Processing** | Simple iteration | Async iteration with streaming |
| **Use Cases** | Short responses, simple interactions | Long responses, user-facing apps |
| **Code Complexity** | Simpler | Slightly more complex |

---

## Troubleshooting

### Common Issues

1. **Error: "AZURE_OPENAI_ENDPOINT not found"**
   - Ensure `.env` file exists in the script directory
   - Verify all required environment variables are set
   - Check for typos in variable names

2. **Error: "Authentication failed"**
   - Verify your Azure credentials are correct
   - Check that API key hasn't expired
   - Ensure you have proper Azure permissions

3. **Script runs but agent doesn't respond**
   - Check your Azure OpenAI service is running
   - Verify the deployment name matches your Azure setup
   - Check API rate limits haven't been exceeded

4. **Streaming output appears incomplete**
   - This is normal for very long responses
   - Try a different query to test
   - Check console output buffer settings

---

## Challenge Exercises

Once you've completed both scripts, try these challenges:

### Challenge 1: Custom Agent
Create your own agent with different instructions:
- A code reviewer agent
- A creative writing assistant
- A math tutor
- A customer service representative

### Challenge 2: Enhanced Streaming
Modify the streaming agent to:
- Display response time statistics
- Count words as they stream in
- Add color to streaming output (using ANSI colors)
- Save streamed responses to a file

### Challenge 3: Error Handling
Add error handling to both scripts:
- Handle network timeouts
- Catch invalid queries
- Implement retry logic for failed requests

### Challenge 4: Multi-Agent Comparison
Create two agents with different instructions and compare their responses to the same query.

---

## Summary

You've successfully learned:
✓ How to create an Azure OpenAI chat client
✓ How to define agents with specific instructions
✓ How to execute basic queries synchronously
✓ How to stream responses asynchronously
✓ The differences between standard and streaming execution

These fundamentals are the foundation for more advanced agent capabilities like function calling, tool use, and multi-agent orchestration.

---

## Next Steps

After completing this exercise, explore:
- **Exercise 2**: Function tools and agent capabilities
- **Exercise 3**: Multi-turn conversations
- **Exercise 4**: Advanced streaming patterns
- **Exercise 5**: Error handling and resilience

---

## Additional Resources

- [Microsoft Agent Framework Documentation](https://microsoft.com/agents)
- [Azure OpenAI Documentation](https://learn.microsoft.com/azure/ai-services/openai/)
- [Python AsyncIO Guide](https://docs.python.org/3/library/asyncio.html)

---

## Questions?

If you encounter any issues or have questions:
1. Check the Troubleshooting section above
2. Review the comments in the Python scripts
3. Consult the provided demo notebooks for reference
4. Contact your instructor or teaching assistant

---

**Happy Learning! 🚀**
