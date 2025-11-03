from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import FileWriterTool

@CrewBase
class Tester():
    """African Governance Analysis crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # Agents defined in agents.yaml
    @agent
    def governance_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['governance_researcher'], # type: ignore[index]
            verbose=True
        )

    @agent
    def policy_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['policy_analyst'], # type: ignore[index]
            verbose=True
        )

    @agent
    def data_visualization_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['data_visualization_specialist'], # type: ignore[index]
            tools=[FileWriterTool()],
            verbose=True
        )

    @agent
    def reporting_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['reporting_analyst'], # type: ignore[index]
            verbose=True
        )

    # Tasks defined in tasks.yaml
    @task
    def governance_research_task(self) -> Task:
        return Task(
            config=self.tasks_config['governance_research_task'], # type: ignore[index]
        )

    @task
    def policy_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['policy_analysis_task'], # type: ignore[index]
        )

    @task
    def data_visualization_task(self) -> Task:
        return Task(
            config=self.tasks_config['data_visualization_task'], # type: ignore[index]
        )

    @task
    def analytical_brief_task(self) -> Task:
        return Task(
            config=self.tasks_config['analytical_brief_task'], # type: ignore[index]
            #output_file='african_governance_brief.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the African Governance Analysis crew"""
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )