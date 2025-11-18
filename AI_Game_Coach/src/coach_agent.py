import os
import openai

# --- Configuration ---
# To use the coaching agent, you need an API key from an LLM provider like OpenAI.
# 1. Get your API key from https://platform.openai.com/account/api-keys
# 2. Set it as an environment variable named 'OPENAI_API_KEY'.
#    - On Windows: setx OPENAI_API_KEY "your_key_here"
#    - On macOS/Linux: export OPENAI_API_KEY="your_key_here"
#    (You'll need to restart your terminal/IDE after setting the variable)

try:
    openai.api_key = os.environ["OPENAI_API_KEY"]
except KeyError:
    print("ERROR: OPENAI_API_KEY environment variable not set.")
    print("The Coach Agent will not be able to provide feedback.")
    openai.api_key = None

def generate_coaching_feedback(metrics):
    """
    Uses an LLM to generate coaching feedback based on performance metrics.

    Args:
        metrics (dict): A dictionary containing performance data, e.g.,
                        {'accuracy': 25.5, 'movement_score': 3.1, ...}

    Returns:
        str: A string containing personalized coaching feedback. Returns a
             default message if the API key is not configured.
    """
    if not openai.api_key:
        return "AI Coach is unavailable. Please configure your OpenAI API key."

    # Create a detailed prompt for the LLM
    prompt = f"""
    You are an expert eSports coach for FPS games like Valorant and CS2.
    Analyze the following player performance metrics and provide constructive feedback.
    Be encouraging and offer specific, actionable advice, including potential training exercises.

    **Player Performance Data:**
    - Player Accuracy: {metrics.get('accuracy', 'N/A'):.2f}%
    - Movement Score (distance traveled per second): {metrics.get('movement_score', 'N/A'):.2f}
    - Weapon Handling Rating: {metrics.get('weapon_handling', 'N/A')}
    - Tactical Suggestion: {metrics.get('tactical_suggestion', 'N/A')}
    - Enemy Engagement Analysis: {metrics.get('engagement_summary', 'N/A')}

    **Your Task:**
    1.  **Overall Summary:** Give a brief, one-sentence summary of the player's performance.
    2.  **Strengths:** Identify one key strength based on the data.
    3.  **Areas for Improvement:** Identify the most critical area that needs improvement.
    4.  **Actionable Advice & Drills:** Provide 2-3 specific, actionable tips and suggest one or two in-game or aim trainer drills to help them improve. For example, if their accuracy is low, suggest a specific drill in an aim trainer like KovaaK's or Aim Lab. If their movement is inefficient, suggest a specific movement drill.

    Structure your response clearly with headings.
    """

    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",  # Or "gpt-4" for higher quality
            messages=[
                {"role": "system", "content": "You are an expert eSports coach."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=400
        )
        return response.choices[0].message.content

    except Exception as e:
        print(f"An error occurred with the OpenAI API: {e}")
        return f"Error generating feedback: {e}"

if __name__ == '__main__':
    # Example Usage
    if openai.api_key:
        print("OpenAI API key found. Generating example feedback...")
        
        mock_metrics = {
            'accuracy': 18.7,
            'movement_score': 15.2,
            'weapon_handling': 'Average',
            'tactical_suggestion': 'Tends to stay in one position for too long after contact.',
            'engagement_summary': {'total_enemy_appearances': 25, 'primary_engagement_type': 'Mid-range'}
        }

        feedback = generate_coaching_feedback(mock_metrics)

        print("\n--- AI Coach Feedback ---")
        print(feedback)
        print("-----------------------\n")
    else:
        print("Skipping example usage because OpenAI API key is not set.")
