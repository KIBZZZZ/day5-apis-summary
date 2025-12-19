"""
Unified Demo:  Showcase all Week 1 capabilities
This single file demonstrates the power of your Week 1 projects
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def demo_menu():
    """Main demo menu"""
    
    print("\n" + "="*70)
    print("🚀 WEEK 1 AI AUTOMATION PORTFOLIO - UNIFIED DEMO")
    print("="*70)
    print("\nShowcase of all Week 1 capabilities:\n")
    print("1. ✏️  TEXT IMPROVEMENT (Day 1)")
    print("2. 📧 EMAIL AUTOMATION (Day 2)")
    print("3. 📄 DOCUMENT PROCESSING (Day 3)")
    print("4. 📊 BATCH OPERATIONS (Day 4)")
    print("5. 🎯 QUICK EXAMPLES")
    print("6. 📈 PORTFOLIO STATS")
    print("7. Exit")
    
    return input("\nSelect demo (1-7): ").strip()

def text_improvement_demo():
    """Demo:  Text improvement capabilities"""
    
    print("\n" + "="*70)
    print("✏️ TEXT IMPROVEMENT DEMO (Day 1)")
    print("="*70)
    
    sample_text = """
    The quick brown fox jump over the lazy dog. This is a bad written 
    sentance with many erors. We need to improve it for proffesional use.
    """
    
    print(f"\n📝 Original text:\n{sample_text}\n")
    
    # Improve text
    response = client.chat.completions. create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a professional editor. Improve the text for clarity, grammar, and professionalism."
            },
            {
                "role": "user",
                "content": f"Improve this text:\n\n{sample_text}"
            }
        ],
        temperature=0.3,
        max_tokens=200
    )
    
    improved = response.choices[0].message. content
    print(f"✅ Improved text:\n{improved}\n")
    print(f"📊 Tokens used: {response.usage.total_tokens}")
    print(f"💰 Cost: ${response.usage. total_tokens * 0.00015 / 1000:.6f}")

def email_automation_demo():
    """Demo: Email automation capabilities"""
    
    print("\n" + "="*70)
    print("📧 EMAIL AUTOMATION DEMO (Day 2)")
    print("="*70)
    
    sample_email = """
    Subject:  Urgent: System Down! 
    
    Hi there,
    
    Our main database is experiencing issues and we need immediate help.
    This is affecting all our users and we're losing money every minute.
    
    Can you help ASAP?
    
    Thanks
    """
    
    print(f"📨 Received email:\n{sample_email}\n")
    
    # Analyze email
    print("🔍 Analyzing email...")
    analysis_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Analyze emails for:  type (technical, sales, support), priority (low/medium/high), sentiment (positive/neutral/negative)"
            },
            {
                "role": "user",
                "content": f"Analyze this email:\n\n{sample_email}"
            }
        ],
        temperature=0.3,
        max_tokens=150
    )
    
    analysis = analysis_response.choices[0].message.content
    print(f"\n📊 Analysis:\n{analysis}\n")
    
    # Generate response
    print("✍️ Generating professional response...")
    response_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Write professional, helpful email responses.  Be concise but thorough."
            },
            {
                "role": "user",
                "content": f"Generate a professional response to this email:\n\n{sample_email}"
            }
        ],
        temperature=0.7,
        max_tokens=300
    )
    
    response = response_response.choices[0].message.content
    print(f"\n✅ Generated response:\n{response}\n")
    
    total_tokens = analysis_response.usage.total_tokens + response_response.usage.total_tokens
    cost = total_tokens * 0.00015 / 1000 + (response_response.usage.total_tokens - analysis_response.usage.total_tokens) * 0.0006 / 1000
    print(f"💰 Total cost: ${cost:.6f}")

def document_processing_demo():
    """Demo: Document processing capabilities"""
    
    print("\n" + "="*70)
    print("📄 DOCUMENT PROCESSING DEMO (Day 3)")
    print("="*70)
    
    sample_doc = """
    Machine Learning in 2024: A Comprehensive Overview
    
    Machine learning has evolved dramatically. In 2023, transformer models dominated the landscape. 
    GPT-4 showed remarkable reasoning capabilities.  Claude demonstrated impressive long-context handling.
    
    Key Developments:
    - Multimodal AI systems combining text, image, and video
    - Efficient smaller models outperforming larger ones
    - Improved safety and alignment techniques
    - Real-world applications in healthcare, finance, and science
    
    Challenges:
    - Energy consumption and environmental impact
    - Data privacy and security concerns
    - Model interpretability and explainability
    - Bias and fairness issues
    
    Future Outlook:
    We expect continued progress in multiple directions:  better language models, 
    improved reasoning, and broader real-world applications.
    """
    
    print(f"📖 Document:\n{sample_doc}\n")
    
    # Create summary
    print("📝 Creating summary...")
    summary_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Create concise, informative summaries that capture key points."
            },
            {
                "role": "user",
                "content": f"Summarize this document in 3-4 sentences:\n\n{sample_doc}"
            }
        ],
        temperature=0.3,
        max_tokens=150
    )
    
    summary = summary_response.choices[0].message.content
    print(f"\n✅ Summary:\n{summary}\n")
    
    # Answer questions
    print("❓ Answering questions about the document...")
    qa_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Answer questions based on the provided document.  Be accurate and concise."
            },
            {
                "role": "user",
                "content": f"Document:\n{sample_doc}\n\nQuestion: What are the main challenges mentioned?"
            }
        ],
        temperature=0.3,
        max_tokens=200
    )
    
    answer = qa_response.choices[0].message.content
    print(f"\n✅ Answer:\n{answer}\n")
    
    total_tokens = summary_response.usage.total_tokens + qa_response.usage.total_tokens
    cost = total_tokens * 0.00015 / 1000
    print(f"💰 Total cost: ${cost:.6f}")

def batch_operations_demo():
    """Demo: Batch operations"""
    
    print("\n" + "="*70)
    print("📊 BATCH OPERATIONS DEMO (Day 4)")
    print("="*70)
    
    items = [
        "Create a blog post about AI safety",
        "Write product description for coffee maker",
        "Generate social media post about web3"
    ]
    
    print(f"\n🔄 Processing {len(items)} items in batch.. .\n")
    
    total_tokens = 0
    
    for i, item in enumerate(items, 1):
        print(f"[{i}/{len(items)}] Processing: {item[: 50]}...")
        
        response = client.chat.completions. create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional content creator. Create engaging, high-quality content."
                },
                {
                    "role": "user",
                    "content": item
                }
            ],
            temperature=0.8,
            max_tokens=200
        )
        
        total_tokens += response.usage.total_tokens
        print(f"   ✅ Done ({response.usage.total_tokens} tokens)")
    
    print(f"\n📊 Batch Summary:")
    print(f"   Items processed: {len(items)}")
    print(f"   Total tokens:  {total_tokens}")
    print(f"   Cost: ${(total_tokens * 0.00015) / 1000:.6f}")
    print(f"   Average per item:  ${(total_tokens * 0.00015) / 1000 / len(items):.6f}")

def quick_examples():
    """Quick code examples"""
    
    print("\n" + "="*70)
    print("🎯 QUICK CODE EXAMPLES")
    print("="*70)
    
    examples = [
        {
            "name": "Simple API Call",
            "code": """
response = client.chat.completions. create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content":  "Hello! "}]
)
print(response.choices[0].message.content)
            """
        },
        {
            "name": "With Temperature Control",
            "code": """
# Factual:  use low temperature
response = client.chat. completions.create(
    model="gpt-4o-mini",
    messages=[... ],
    temperature=0.3  # More predictable
)

# Creative: use high temperature
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[...],
    temperature=0.8  # More creative
)
            """
        },
        {
            "name": "Error Handling",
            "code":  """
try:
    response = client.chat.completions.create(...)
except openai.APIError as e:
    print(f"API Error: {e}")
    # Implement retry logic
            """
        },
        {
            "name":  "Cost Tracking",
            "code": """
response = client.chat.completions. create(...)
tokens = response.usage.total_tokens
cost = (tokens / 1000) * 0.00015  # gpt-4o-mini
print(f"Cost: ${cost:.6f}")
            """
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n{i}. {example['name']}")
        print("-"*70)
        print(example['code']. strip())

def portfolio_stats():
    """Show portfolio statistics"""
    
    print("\n" + "="*70)
    print("📈 PORTFOLIO STATISTICS")
    print("="*70)
    
    stats = {
        "Total Projects": "4 major projects + utilities",
        "Lines of Code": "~3,500",
        "Functions Created": "~120",
        "API Calls Made": "~200",
        "Total Cost": "~$1. 00",
        "Remaining Budget": "~$4.00",
        "Learning Hours": "~40 hours",
        "GitHub Commits": "~50+",
        "Documentation Pages": "10+",
        "Readiness Level": "Production-ready code"
    }
    
    for key, value in stats.items():
        print(f"  {key: 25} {value}")
    
    print("\n🚀 Ready for:")
    readiness = [
        "Freelance projects",
        "Client demos",
        "Portfolio showcase",
        "Interview discussions",
        "Week 2 integrations"
    ]
    
    for item in readiness:
        print(f"  ✅ {item}")

def main():
    """Main function"""
    
    while True:
        choice = demo_menu()
        
        if choice == "1":
            text_improvement_demo()
        elif choice == "2":
            email_automation_demo()
        elif choice == "3":
            document_processing_demo()
        elif choice == "4":
            batch_operations_demo()
        elif choice == "5":
            quick_examples()
        elif choice == "6":
            portfolio_stats()
        elif choice == "7":
            print("\n👋 Thanks for exploring Week 1 projects!")
            break
        else: 
            print("Invalid choice!")
        
        input("\n🔄 Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Demo closed")