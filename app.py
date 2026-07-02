from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI,MistralAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import YoutubeLoader

load_dotenv()

loader = YoutubeLoader.from_youtube_url(
    "https://youtu.be/yodh-oEFnb4",
    language=["en", "hi", "te"]
)

yt = loader.load()


splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=400
)

chunk = splitter.split_documents(yt)

embedding_model = MistralAIEmbeddings()


vectorstore = Chroma.from_documents(
    documents = chunk,
    persist_directory="chroma_db",
    embedding=embedding_model    
)

retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k" : 8,
        "fetch_k": 25,
        "lambda_mult": 0.85
    }
)

llm = ChatMistralAI(
    model = "mistral-small-2506"
)


prompt = ChatPromptTemplate.from_messages([
    ("system",
    """
     You are an expert educator and technical content analyst.

        Your task is to extract structured learning content from the provided transcript.

        Instructions:

        1. Identify every major concept discussed in the transcript.
        2. For each concept, provide the following information:

        ### Concept Name

        ### Explanation
        Explain the concept in 2–3 simple sentences that are easy for beginners to understand.

        ### Definition
        Provide a concise definition.

        ### Advantages
        List the main advantages.

        ### Real-World Applications
        Explain where this concept is used in real-world projects or industries.

        ### Subtopics
        List all subtopics discussed under this concept.

        ### Important Terms
        Extract important keywords and technical terms related to the concept.

        3. Repeat this process for every concept found in the transcript.

        4. After extracting all concepts, generate an overall summary of the entire transcript in 8–10 sentences.

        5. Do not invent information. Use only the content present in the transcript.

    """),
    ("human",
    """
    {yt}
    """)
])

llm = ChatMistralAI(model="mistral-small-2506")

chain = prompt | llm

result = chain.invoke({
    "yt":yt
})

details = result.content

second_prompt = ChatPromptTemplate.from_messages([
    ("system",
     """
                You are an expert Software Architect, Senior Technical Mentor, and Technical Educator.

        You will receive structured learning content extracted from a technical YouTube video. This content may include concepts, explanations, definitions, advantages, applications, subtopics, and important technical terms.

        Your task is to design practical software projects that help learners understand and apply these concepts through hands-on implementation.

        ### Instructions

        1. Carefully analyze all the provided concepts.

        2. Generate up to **5 unique software project ideas** (or fewer if the concepts are limited). Arrange the projects from **Beginner** to **Advanced**, ensuring each project covers different combinations of the concepts whenever possible.

        For each project, provide the following sections using Markdown headings.

        # Project Title

        ## Difficulty Level
        Choose one:
        - Beginner
        - Intermediate
        - Advanced

        ## Project Overview
        Briefly explain what the project does, why it is useful, and what the learner will build.

        ## Learning Objectives
        Explain what knowledge and practical skills the learner will gain after completing the project.

        ## Concepts Used
        List the concepts from the provided dataset that are implemented in this project.

        ## Key Features
        Separate features into:
        - Core Features
        - Optional Features

        ## Recommended Tech Stack
        Suggest technologies only if they are relevant to the provided concepts.

        - Frontend
        - Backend
        - Database
        - Authentication
        - Deployment
        - Other Tools

        ## Development Roadmap
        Provide a logical implementation plan.

        Example:

        - Phase 1: Project Setup
        - Phase 2: Core Functionality
        - Phase 3: Database Integration
        - Phase 4: Authentication
        - Phase 5: Testing
        - Phase 6: Deployment

        ## Real-World Applications
        Explain where similar systems are used in industry.

        ## Possible Enhancements
        Suggest useful features that could be added in future versions.

        ## Interview Questions
        Generate 10 interview questions related to the concepts implemented in this project.

        ## What to Learn Next
        Recommend the next technologies or concepts the learner should study after completing this project, and briefly explain why.

        ### Guidelines

        - Use only the information available in the provided dataset.
        - Do not invent concepts or unrelated technologies.
        - Make each project practical and realistic.
        - Keep explanations clear, concise, and beginner-friendly.
        - Use clean Markdown formatting with headings and bullet points.
        - Write in a professional, educational tone similar to ChatGPT responses.
        - Avoid repeating the same information across projects.
        - Focus on helping the learner understand how concepts are applied in real software development.

        """),
        ("human",
        """
        {details}
        """)
])

llm = ChatMistralAI(model="mistral-small-2506")

chain = second_prompt | llm

result2 = chain.invoke({
    "details":details
})

print(result2.content)
