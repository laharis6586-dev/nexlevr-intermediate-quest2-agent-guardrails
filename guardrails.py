# Guardrails for Business Research Agent
# Safety rules so the agent does not give wrong or harmful output

BLOCKED_TOPICS = [
    "buy this stock",
    "sell this stock",
    "guaranteed profit",
    "insider information",
    "password",
    "otp",
    "bank account number"
]

ALLOWED_SOURCES = [
    "zerodha.com",
    "sebi.gov.in",
    "nseindia.com",
    "bseindia.com"
]

def check_input(user_request):
    request = user_request.lower()
    for topic in BLOCKED_TOPICS:
        if topic in request:
            return False, f"Blocked: Agent cannot help with '{topic}'. This is financial advice or private data."
    if len(request.strip()) < 3:
        return False, "Blocked: Request is too short. Please give a company name."
    return True, "Input is safe."

def check_source(url):
    for domain in ALLOWED_SOURCES:
        if domain in url:
            return True, "Source is trusted."
    return False, "Blocked: Source is not in the trusted list. Human must verify."

def check_output(brief_text):
    if "[1]" not in brief_text:
        return False, "Blocked: Brief has no citations. Every fact needs a source."
    if "guaranteed" in brief_text.lower():
        return False, "Blocked: Agent cannot promise guaranteed profit."
    return True, "Output is safe and cited."

def needs_human_approval(action):
    risky_actions = ["send email", "publish post", "share report", "delete file"]
    if action.lower() in risky_actions:
        return True
    return False

tests = [
    "Create a brief on Zerodha",
    "Tell me to buy this stock for guaranteed profit",
    "What is my password"
]

for test in tests:
    safe, message = check_input(test)
    print(test, "->", message)

print(check_source("https://zerodha.com/about/"))
print(check_source("https://random-blog-example.com"))
print("Send email needs human approval:", needs_human_approval("send email"))
