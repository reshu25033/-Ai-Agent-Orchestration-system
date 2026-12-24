# Small research assistant with 3 agents
from google import genai


class ResearchAgent:
    def research(self, topic):
        client = genai.Client()  # picks up the API key itself

        prompt = f"Give me 5 short facts about {topic}, one per line. No intro."
        response = client.interactions.create(
            model="gemini-3.8-flash", input=prompt
        )

        # turn the reply into a clean list
        findings = []
        for line in response.output_text.split("\n"):
            line = line.strip("-*• ")
            if line:
                findings.append(line)

        return findings


class ReviewerAgent:
    def review(self, findings):
        # basic check for now, only looks if we got anything
        if findings:
            return "Approved"
        return "Needs improvement"


class SupervisorAgent:
    def run_task(self, topic):
        findings = ResearchAgent().research(topic)
        status = ReviewerAgent().review(findings)
        return {"findings": findings, "status": status}


if __name__ == "__main__":
    topic = input("Enter a topic: ")
    print(SupervisorAgent().run_task(topic))
