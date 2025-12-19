import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Pricing (as of Dec 2024)
PRICING = {
    "gpt-4o-mini": {
        "input":  0.00015,   # per 1K tokens
        "output": 0.0006    # per 1K tokens
    },
    "gpt-4o": {
        "input": 0.0025,
        "output": 0.01
    }
}

def estimate_tokens(text):
    """Rough estimation:  1 token ≈ 4 characters"""
    return len(text) // 4

def calculate_cost(input_tokens, output_tokens, model="gpt-4o-mini"):
    """Calculate cost based on token usage"""
    pricing = PRICING. get(model, PRICING["gpt-4o-mini"])
    
    input_cost = (input_tokens / 1000) * pricing["input"]
    output_cost = (output_tokens / 1000) * pricing["output"]
    
    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total":  input_cost + output_cost
    }

def project_cost_calculator():
    """Interactive cost calculator for projects"""
    
    print("\n" + "="*70)
    print("          💰 AI API COST CALCULATOR 💰")
    print("="*70)
    
    print("\nWhat do you want to calculate?")
    print("1. Estimate cost for a single API call")
    print("2. Calculate cost for a project")
    print("3. Optimize your usage")
    print("4. Compare models (gpt-4o-mini vs gpt-4o)")
    
    choice = input("\nSelect option (1-4): ").strip()
    
    if choice == "1":
        single_call_estimator()
    elif choice == "2":
        project_calculator()
    elif choice == "3":
        optimization_suggestions()
    elif choice == "4":
        model_comparison()
    else:
        print("Invalid choice!")

def single_call_estimator():
    """Estimate cost for a single API call"""
    
    print("\n" + "-"*70)
    print("SINGLE API CALL COST ESTIMATOR")
    print("-"*70)
    
    # Get input details
    print("\nEnter sample input text (or word count):")
    input_text = input("> ")
    
    print("\nExpected output length (in words):")
    output_words = input("> ")
    
    # Calculate
    if input_text.isdigit():
        input_tokens = int(input_text) // 0.75  # words to tokens
    else:
        input_tokens = estimate_tokens(input_text)
    
    output_tokens = int(output_words) // 0.75 if output_words. isdigit() else 100
    
    # Show both models
    print("\n" + "="*70)
    print("COST ESTIMATES")
    print("="*70)
    
    for model in ["gpt-4o-mini", "gpt-4o"]:
        costs = calculate_cost(input_tokens, output_tokens, model)
        print(f"\n{model}:")
        print(f"  Input tokens: {input_tokens:,} → ${costs['input_cost']:.6f}")
        print(f"  Output tokens: {output_tokens:,} → ${costs['output_cost']:.6f}")
        print(f"  TOTAL: ${costs['total']:. 6f}")
    
    # Calculate how many calls possible with $5
    mini_cost = calculate_cost(input_tokens, output_tokens, "gpt-4o-mini")['total']
    calls_possible = 5.00 / mini_cost if mini_cost > 0 else 0
    
    print(f"\n💡 With $5 credit and gpt-4o-mini:")
    print(f"   You can make ~{int(calls_possible):,} calls like this!")

def project_calculator():
    """Calculate total cost for a project"""
    
    print("\n" + "-"*70)
    print("PROJECT COST CALCULATOR")
    print("-"*70)
    
    print("\nHow many API calls will your project make?")
    num_calls = int(input("> "))
    
    print("\nAverage input tokens per call:")
    avg_input = int(input("> "))
    
    print("\nAverage output tokens per call:")
    avg_output = int(input("> "))
    
    # Calculate for both models
    print("\n" + "="*70)
    print("PROJECT COST ESTIMATES")
    print("="*70)
    
    for model in ["gpt-4o-mini", "gpt-4o"]:
        single_cost = calculate_cost(avg_input, avg_output, model)['total']
        total_cost = single_cost * num_calls
        
        print(f"\n{model}:")
        print(f"  Cost per call: ${single_cost:. 6f}")
        print(f"  Total cost ({num_calls: ,} calls): ${total_cost:.2f}")
        
        if total_cost <= 5.00:
            print(f"  ✅ Within $5 free credit!")
        else:
            print(f"  ⚠️  Exceeds free credit by ${total_cost - 5.00:.2f}")

def optimization_suggestions():
    """Provide cost optimization suggestions"""
    
    print("\n" + "="*70)
    print("💡 COST OPTIMIZATION TIPS")
    print("="*70)
    
    tips = [
        {
            "tip": "Always use gpt-4o-mini for learning/testing",
            "savings": "16x cheaper than GPT-4",
            "example": "Same 1000 calls:  $1.50 vs $24.00"
        },
        {
            "tip": "Set max_tokens limits",
            "savings": "Prevents runaway costs",
            "example":  "max_tokens=300 instead of unlimited"
        },
        {
            "tip": "Cache common responses",
            "savings": "Reduce redundant API calls",
            "example": "Store FAQs locally, only call for unique questions"
        },
        {
            "tip":  "Use lower temperature for factual tasks",
            "savings": "More deterministic = fewer retries",
            "example": "temp=0.3 for analysis vs temp=0.7 for writing"
        },
        {
            "tip":  "Batch process when possible",
            "savings": "Optimize context reuse",
            "example": "Process 10 docs in sequence vs 10 separate calls"
        },
        {
            "tip":  "Truncate long inputs intelligently",
            "savings": "Reduce input token costs",
            "example": "First/last 5000 chars instead of full 50K document"
        }
    ]
    
    for i, tip_data in enumerate(tips, 1):
        print(f"\n{i}. {tip_data['tip']}")
        print(f"   💰 Savings: {tip_data['savings']}")
        print(f"   📊 Example: {tip_data['example']}")
    
    # Calculate potential savings
    print("\n" + "-"*70)
    print("💡 YOUR POTENTIAL SAVINGS:")
    print("-"*70)
    
    print("\nIf you're currently using GPT-4 and switch to gpt-4o-mini:")
    current_usage = input("How much are you spending per month?  $")
    
    try:
        current = float(current_usage)
        optimized = current / 16  # 16x cheaper
        savings = current - optimized
        
        print(f"\n✅ Optimized cost: ${optimized:.2f}/month")
        print(f"💰 You'd save: ${savings:.2f}/month")
        print(f"📈 Annual savings: ${savings * 12:. 2f}")
    except: 
        print("Invalid amount!")

def model_comparison():
    """Compare different models"""
    
    print("\n" + "="*70)
    print("🔍 MODEL COMPARISON:  gpt-4o-mini vs gpt-4o")
    print("="*70)
    
    scenarios = [
        {
            "name": "Quick text improvement (200 words)",
            "input": 800,
            "output": 250
        },
        {
            "name": "Email response generation (150 words)",
            "input":  600,
            "output": 200
        },
        {
            "name": "Document summary (2000 words → 300 words)",
            "input":  8000,
            "output": 400
        },
        {
            "name": "Q&A on document (500 word context)",
            "input": 2000,
            "output": 150
        }
    ]
    
    for scenario in scenarios: 
        print(f"\n📋 Scenario: {scenario['name']}")
        print("-"*70)
        
        for model in ["gpt-4o-mini", "gpt-4o"]:
            cost = calculate_cost(scenario['input'], scenario['output'], model)
            print(f"{model: 15} → ${cost['total']:.6f} per call")
        
        # Calculate savings
        mini_cost = calculate_cost(scenario['input'], scenario['output'], "gpt-4o-mini")['total']
        gpt4_cost = calculate_cost(scenario['input'], scenario['output'], "gpt-4o")['total']
        savings = ((gpt4_cost - mini_cost) / gpt4_cost) * 100
        
        print(f"💰 Savings with mini: {savings:.1f}%")
        
        # How many calls with $5
        calls_mini = 5.00 / mini_cost
        calls_gpt4 = 5.00 / gpt4_cost
        
        print(f"📊 With $5 credit: {int(calls_mini)} mini calls vs {int(calls_gpt4)} GPT-4 calls")
    
    print("\n" + "="*70)
    print("🎯 RECOMMENDATION:")
    print("="*70)
    print("✅ Use gpt-4o-mini for:")
    print("   • Learning and practice")
    print("   • Production applications with high volume")
    print("   • Most automation tasks")
    print("   • When speed matters")
    print("\n🔵 Consider GPT-4o for:")
    print("   • Complex reasoning tasks")
    print("   • Critical business decisions")
    print("   • When absolute best quality needed")
    print("   • Low-volume, high-stakes applications")

def main():
    """Main function"""
    while True:
        project_cost_calculator()
        
        again = input("\n🔄 Calculate again? (y/n): ").strip().lower()
        if again != 'y':
            print("\n💰 Remember: Smart optimization = more projects with $5!")
            print("👋 Happy building!")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Calculator closed")