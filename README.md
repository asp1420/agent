- # Artificial Intelligence for Decision-Making: an Institutional Data Assistant for the Results-Based Management Directorate of Honduras"
  
  This project presents the base code implemented in the project *Artificial Intelligence for Decision-Making: an Institutional Data Assistant for the Results-Based Management Directorate of Honduras* supported by World Bank and Honduras Goverment.  
- ## Team
	* WB Project leader: Yolanda Martínez Mancilla
	* WB PM: Enric Vall García
	* WB Technical Consultants: E. Ulises Moya Sánchez, Abraham Sánchez, and Alejandro Zarate Macías
	* HN leader:
	* HN PM:
	* HN Technical leader:

- ## 📝 Overview
  
	### The Challenge

    * Budget and Performance Information Access is Complex and Time-Consuming
	* Data is fragmented across multiple systems and queries.
	* Analyzing budget and performance requires specialized technical knowledge.
	* Valuable time is lost searching for and consolidating information.  
  
        💡 We need a more intuitive and faster way to access these insights.

   ### Solution 
   A conversational AI assistant designed to interact with structured and unstructured data using natural language.
   
   ### Benefits
  
  ✅ Responses based on official data sources (requires verification).  
  🌐 Simplifies access - anyone can obtain insights without being a database expert.  
  🖥️ Demand-ready, scalable infrastructure thanks to Kubernetes, ensuring availability.  
  
  
  ### Multiagent system 

  The system incorporates specialized sub-agents for different types of queries:  
    - **SQL Sub-agents**: Execute queries on relational databases and return precise results for structured data.
    - **RAG (Retrieval-Augmented Generation) Sub-agents**: Generate contextualized responses by retrieving relevant information from documents and external knowledge sources.
  
  The system supports streaming responses, maintains context in multi-turn conversations, and combines real-time data retrieval with natural language understanding to provide accurate and contextualized answers.  
  
  > This application is generally designed to connect to SQL databases or Markdown-like documents. To provide concrete functionality and for testing purposes, a music context has been configured using the sample Chinook database, which contains information about artists, albums, songs, and purchase records.  
- ## 🎬 Demo
  
  ![Demo showing interaction with the agent, SQL queries, and streaming responses](./media/demo.gif)  


<img width="627" height="423" alt="image" src="https://github.com/user-attachments/assets/7ac2a7ed-9ad8-48d3-a365-bc9e8fca91b8" />


- ## 🤖 LLM Models
  
  This application could uses any LLM models for its operation. We recommend use a reasoning model  for the main agent and SQL agent to make the query.  
-
- **🔍 SQL Sub-Agents**: Direct execution of queries on relational databases
- **📚 RAG Sub-Agents**: Generation of responses based on documents and external knowledge sources
- **🌊 Streaming Responses**: Real-time visualization of results during generation.
- **💾 Context Management**: Persistent conversation memory for multi-turn interactions.
- **🔧 Modular Architecture**: Extensible design for adding new sub-agents and data sources.
  
  > **💡 Note**: This application is designed to connect to SQL databases or Markdown documents. For demonstration and testing, a music context has been configured using the sample Chinook database, which contains information about artists, albums, songs, and purchase records.  
- ## 🛠️ Tools
  
  A terminal application called `test.py` is provided to interact with the agent (see the Basic Usage section).  
- ## 📋 Requirements
- ### 🔧 System Prerequisites
- Docker
- Git LFS
- **Active a valid API key.**
- ### 🔑 API Key Configuration
  Create a `.env` file with the following variable:  
  ```
  XAI_API_KEY=your_api_key_here
  ```
- ### 📦 Dependencies for test.py
- `httpx`
- `rich`
- `prompt_toolkit`
- ## 🚀 Basic Usage
- ### 1. 🏗️ Building the Docker Image
  
  Run the following command to build the Docker image:  
  
  ```bash
  docker build -t agente agent/
  ```
- ### 2. 🐳 Running the Container
  
  Start the container with the following command:  
  
  ```bash
  docker run --rm -p 8000:8000 --env-file .env --name api agente
  ```
- ### 3. 💬 Interacting with the Agent
  
  The application includes a terminal interface that allows communication with the REST API. To use it:  
  
  ```bash
  python test.py
  ```
- ## 📜 License
  
  This project is under the MIT License - see the [LICENSE](./LICENSE) file for details.  
- ## 🙏 Acknowledgments
- ### 🧠 AI and Machine Learning Frameworks
- [Hugging Face](https://huggingface.co/)
- [LangChain](https://www.langchain.com/)
- [LangGraph](https://www.langchain.com/langgraph)
- [FAISS](https://faiss.ai/)
- ### 🌐 Web Framework
- [FastAPI](https://fastapi.tiangolo.com/)
