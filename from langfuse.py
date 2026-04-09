import os
from dotenv import load_dotenv
from langfuse import observe
from langfuse.openai import OpenAI as LangfuseOpenAI

load_dotenv() # 加载 .env 文件中的环境变量

client = LangfuseOpenAI(
    api_key=os.getenv("ARK_API_KEY"),
    base_url="https://ark.cn-beijing.volces.com/api/v3",
)

@observe()
def story():
    # 填入您在火山方舟平台上创建的推理接入点 (Endpoint ID)，2100913067
    response = client.chat.completions.create(
        model="ep-m-20260316201249-f47mg", 
        messages=[{"role": "user", "content": "What is Langfuse?"}]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print(story())