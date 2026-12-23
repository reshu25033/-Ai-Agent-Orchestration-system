# AI Agent Orchestration System
# First version - Basic multi-agent workflow


class ResearchAgent:

    def research(self, topic):
        print("\nResearch Agent: Working on the topic...")

        # Creating a simple research summary for testing
        result = {
            "topic": topic,
            "findings": [
                f"Understanding the basics of {topic}",
                f"Exploring important applications of {topic}",
                f"Identifying its benefits and challenges"
            ]
        }

        return result


class ReviewerAgent:

    def review(self, research_data):
        print("Reviewer Agent: Checking the findings...")

        # Checking whether the research has useful information
        if research_data["findings"]:
            status = "Approved"
        else:
            status = "Needs improvement"

        return {
            "topic": research_data["topic"],
            "findings": research_data["findings"],
            "status": status
        }


class SupervisorAgent:

    def __init__(self):
        self.researcher = ResearchAgent()
        self.reviewer = ReviewerAgent()

    def run_task(self, topic):
        print("\nSupervisor Agent: Starting the task...")

        research_data = self.researcher.research(topic)

        reviewed_data = self.reviewer.review(research_data)

        print("\nTask completed!")

        return reviewed_data


# Main program
if __name__ == "__main__":

    supervisor = SupervisorAgent()

    topic = input("Enter a research topic: ")

    final_report = supervisor.run_task(topic)

    print(final_report)

print("Topic:", final_report["topic"])

for finding in final_report["findings"]:
    print("-", finding)

print("Review Status:", final_report["status"])
