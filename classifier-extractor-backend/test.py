from services.llm_service import llm_service

prompt = "Who are you and do you know which address you are running on?"
response = llm_service.call_llm(
    prompt=prompt,
    system_prompt="You are a helpful assistant.",
    response_format="text"
)

print(response)

#To do
#api layers securing APIS