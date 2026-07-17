import json
import requests
import ollama
from bs4 import BeautifulSoup
from datetime import datetime

# Configure your choice model (DeepSeek-R1 or Qwen2.5)
MODEL_NAME = "deepseek-r1:5b"

def fetch_web_page(url: str) -> str:
    """Fetches raw webpage text and strips away unneeded UI junk like navbars and footers."""
    try:
        response = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()
            
        return soup.get_text(separator="\n", strip=True)[:6000] # Cap text length per page
    except Exception as e:
        return f"Failed to retrieve page: {str(e)}"

def run_research_pipeline():
    print("=" * 60)
    print("      🔬 LOCAL OLLAMA AI RESEARCH ASSISTANT SYSTEM       ")
    print("=" * 60)
    
    topic = input("\nEnter your research target or question: ").strip()
    if not topic:
        return

    # 1. Simple Mock-Search Mockup / URL Input Integration
    # Tip: Swap this section out with a SerpAPI or DuckDuckGo API loop for full autonomy.
    print("\n[Step 1] Sourcing relevant reference literature URLs...")
    urls = [
        "https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture)",
        "https://arxiv.org/abs/1706.03762" # Example links; use actual sources for your topic
    ]
    
    # 2. Extract context from web literature
    scraped_context = []
    for url in urls[:2]: 
        print(f" -> Mining content from: {url}")
        content = fetch_web_page(url)
        scraped_context.append({"source": url, "text": content})

    # 3. Formulate the comprehensive synthesis instruction
    research_prompt = f"""
    You are an elite academic research assistant. Analyze the collected source materials below to construct a deep literature review on the target topic.
    
    Target Topic: {topic}
    
    Collected Reference Materials:
    {json.dumps(scraped_context, indent=2)}
    
    Requirements:
    - Draft a comprehensive synthesis in clean Markdown.
    - Organize into logical sections: Overview, Technical Core, Critical Nuances, and Key Takeaways.
    - Strictly stick to the truths present in the text data provided. Do not hallucinate external metrics.
    - Include inline source attributions.
    """

    print(f"\n[Step 2] Transmitting extracted data to {MODEL_NAME} for local synthesis...")
    
    try:
        # Stream the analysis processing steps
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": research_prompt}],
            stream=True
        )
        
        print("\n" + "#" * 40 + "\n GENERATED RESEARCH DIGEST \n" + "#" * 40 + "\n")
        
        full_report = ""
        for chunk in response:
            content = chunk['message']['content']
            print(content, end="", flush=True)
            full_report += content
        print("\n")
        
        # 4. Commit findings to a clean local file
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        filename = f"research_digest_{timestamp}.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(full_report)
        print(f"[Success] Local summary saved successfully onto disk as: {filename}")

    except Exception as e:
        print(f"\nExecution error: {e}. Please ensure Ollama is actively running (`ollama serve`).")

if __name__ == "__main__":
    run_research_pipeline()  