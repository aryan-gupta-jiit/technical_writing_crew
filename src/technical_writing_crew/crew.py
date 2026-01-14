import os
import sys
import warnings

# COMPLETELY BLOCK LiteLLM proxy imports
# os.environ['LITELLM_LOG'] = 'ERROR'
# Disable telemetry
os.environ['CREWAI_TRACING_ENABLED'] = 'false'
os.environ['CREWAI_TELEMETRY_ENABLED'] = 'false'

from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from dotenv import load_dotenv

load_dotenv()
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

fast_llm = LLM(
    model="ollama/llama3.2:3b",  # Fast for web searches
    temperature=0.3,
    base_url="http://localhost:11434",
    request_timeout=2400,
    # max_tokens=1024
)
print("✅ LLMs configured:")
print("   - llama3.2:3b (fast) for research tasks")

@CrewBase
class TechnicalWritingCrew():
    """TechnicalWritingCrew crew"""

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # Agents
    @agent
    def technical_researcher(self) -> Agent:
        web_search_tool = SerperDevTool()

        return Agent(
            config=self.agents_config['technical_researcher'],
            llm=fast_llm,
            tools=[web_search_tool],
            allow_delegation=False,
            verbose=True,
            max_execution_time=3600,
            max_iterations=3
        )

    @agent
    def article_strategist(self) -> Agent:
        return Agent(
            config=self.agents_config['article_strategist'],
            llm=fast_llm,
            verbose=True,
            allow_delegation=False,
            max_execution_time=3600,
            max_iterations=3
        )
    
    @agent
    def technical_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['technical_writer'],
            llm=fast_llm,
            verbose=True,
            allow_delegation=False,
            max_execution_time=3600,
            max_iterations=3
        )
    
    @agent
    def technical_editor(self) -> Agent:
        return Agent(
            config=self.agents_config['technical_editor'],
            llm=fast_llm,
            verbose=True,
            allow_delegation=False,
            max_execution_time=3600,
            max_iterations=3
        )

    # Tasks
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task']
        )
    
    @task
    def outline_task(self) -> Task:
        return Task(
            config=self.tasks_config['outline_task']
        )
    
    @task
    def writing_task(self) -> Task:
        return Task(
            config=self.tasks_config['writing_task']
        )
    
    @task
    def editing_task(self) -> Task:
        return Task(
            config=self.tasks_config['editing_task']
        )

    @task
    def formatting_task(self) -> Task:
        return Task(
            config=self.tasks_config['formatting_task'],
            output_file="technical_article.md"
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process= Process.sequential,
            verbose=True
        )
    
print("✅ Crew setup complete")
print("📄 Output will be saved to: reports")
print("🎯 Starting execution...")
print("=" * 60)