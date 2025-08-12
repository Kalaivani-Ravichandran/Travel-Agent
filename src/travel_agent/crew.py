from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from travel_agent.tools.custom_tool import WeatherTool
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class WeekendFunPlanner():
    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            verbose=True
        )

    @agent
    def weatherer(self) -> Agent:
        return Agent(
            config=self.agents_config['weatherer'],
            tools=[WeatherTool()],  # attach weather tool here
            verbose=True
        )

    @agent
    def planner(self) -> Agent:
        return Agent(
            config=self.agents_config['planner'],
            verbose=True
        )

    @agent
    def critic(self) -> Agent:
        return Agent(
            config=self.agents_config['critic'],
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task']
        )

    @task
    def weather_task(self) -> Task:
        return Task(
            config=self.tasks_config['weather_task']
        )

    @task
    def planning_task(self) -> Task:
        return Task(
            config=self.tasks_config['planning_task'],
            output_file='itinerary.md'
        )

    @task
    def critic_task(self) -> Task:
        return Task(
            config=self.tasks_config['critic_task']
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
