import openai
import os

def parse_syllabus(syllabus_text, days, priority_subjects):
    prompt = f"""
    Given the following syllabus:
    {syllabus_text}

    Split this syllabus into a {days}-day study plan. Prioritize the following subjects: {priority_subjects}.
    Make sure harder topics are scheduled earlier, and weekends have lighter loads.

    Return output as a list of daily plans.
    """

    openai.api_key = os.getenv("OPENAI_API_KEY")

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    plan = response['choices'][0]['message']['content']
    return plan