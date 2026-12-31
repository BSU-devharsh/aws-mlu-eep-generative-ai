---
title: "Developing Conversational Applications"
---

# Chapter 2: Developing Conversational Applications

This chapter builds a chatbot. It moves from single questions to multi-turn conversation, assembles a chatbot from a chat model, prompt, and memory, and then customizes it with caching, long-conversation handling, and the wider context a conversation needs.

## Why it matters

A chatbot is the most familiar generative-AI application, and it is the natural
first thing to build with LangChain. This chapter takes you from one-off
question-answering to genuine **conversation**: how chat models work, how to
assemble a chatbot from an LLM, a prompt template, and memory, and how to keep
conversations efficient with caching and smarter memory as they grow long.

## From Q&A to conversation

Many LLMs are tuned and optimized for conversation, **instruction-tuned and chat
models**, and can take a *sequence* of messages as input: a **system** message,
plus past **human** and **AI** messages. Amazon Bedrock offers a suite of
chat-optimized models, including Amazon Nova, Anthropic Claude, Meta Llama,
Mistral, and Cohere Command; check each model card for specifics.

LangChain provides **chat prompt templates** built around these message roles:

```python
chat_template = ChatPromptTemplate([
    ("system", "You are a helpful AI bot. Your name is {name}."),
    ("human", "Hello, how are you doing?"),
    ("ai", "I'm doing well, thanks!"),
    ("human", "{user_input}"),
])
prompt = chat_template.invoke({"name": "Andy", "user_input": "What is your name?"})
```

{ref}`Table 3.2 <tbl-3-qa-vs-chat>` sets out the distinction that organizes this chapter, one property per row.

```{list-table} Table 3.2: Question answering versus conversation
:header-rows: 1
:widths: 50 50
:name: tbl-3-qa-vs-chat

* - Question-Answering (Q&A)
  - Conversation
* - Context is only the latest prompt.
  - Maintains context of all past interactions.
* - Interactions do not persist.
  - Interactions persist by updating the context.
* - No additional modules required.
  - Typically uses a form of memory.
* - Used for standard predictions (content creation).
  - Used for chat applications (like ChatGPT).
```

## Building a chatbot

The simplest chatbot needs just three parts: an **LLM**, a **prompt template**
(defining the bot's role and guidelines), and a **memory module** (to persist
information across turns). The loop is: take user input, combine it with retrieved
memory in the prompt, generate a response, and save the exchange back to memory.

```python
memory = ConversationBufferMemory()
chain = prompt | llm | StrOutputParser()
chat_history = memory.load_memory_variables({}).get("chat_history", "")
response = chain.invoke({"chat_history": chat_history, "input": user_input})
memory.save_context({"input": user_input}, {"output": response})
```

## Customizing chat applications

A working chatbot is only the start. The subsections below cover the changes that make one faster, cheaper, and better at long conversations.

### Caching

Each response consumes cost, compute, and time. **Response caching** stores answers
so that the same or similar prompts return instantly without regenerating,
significantly reducing inference time. Two kinds:

- **In-memory cache**: stored in the application's runtime; fastest, but lost on
  restart.
- **Persistent cache**: stored offline (preferably a database); survives restarts
  and scales better.

Cache deterministic queries (temperature zero); creative responses may be hurt by
caching. Set an expiration so cached answers do not go stale, and size your store
appropriately.

### After a rollback, clear the answers it left behind

A new prompt version tells customers that a refund needs no receipt. You go back to the last version within the hour. The next customer still reads that no receipt is needed. The answer came from your response cache, and the cache was filled by the version you withdrew.

{ref}`Figure 3.3 <fig-bk-cache-key>` shows in Step 1 what belongs in the key, in Step 2 three designs after a rollback, and in Step 3 which cache needs clearing.

```{figure} ../_static/figures/bk_cache_key.*
:name: fig-bk-cache-key
:alt: Three numbered panels. Step 1, the parts of a release, which are the model ID, the prompt version, the guardrail version, the version of the knowledge base, and the inference settings. All of them go into one hash together with the question. Step 2, three designs of the key after prompt 8 is rolled back to prompt 7. With the question only, the customer still gets the wrong answer from the cache. With the question and the model ID, the customer still gets it, because the model did not change. With the question and the whole release, the customer gets the right answer from the model. Step 3, two different caches. A response cache stores whole answers and has to follow the release. Bedrock prompt caching stores the processed beginning of a prompt, and the model still writes a new answer, so there is nothing to clear.
:width: 95%
:align: center
:class: anim-fig

Figure 3.3: The key of a response cache holds the whole release, not only the question
```

**Put the release into the key.** The answer depends on the question, the model ID, the prompt version, the guardrail version, the state of the knowledge base, and the inference settings. Put all of them into the key. A rollback then changes the key, and the old entries are never found again. Do not expect a guide to say this for you. The best practices of Amazon ElastiCache for a semantic cache cover lifetimes, 24 hours for facts that rarely change, and clearing entries by topic when the data changes
([semantic caching](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/semantic-caching-best-practices.html)). They do not mention a change of the model or the prompt. In a semantic cache, give each release its own namespace.

**A cached answer skips the new guardrail.** The guardrail checks an answer when the model writes it. If you tighten the guardrail today, an answer that was stored yesterday goes out unchecked. The guardrail version in the key solves this as well. You can also send stored answers through `ApplyGuardrail` before they go out.

**Prompt caching is different.** Bedrock keeps the processed beginning of a prompt there, and the model still writes a new answer. The next section covers it, and a rollback does not have to clear it.

**Copy, clear, test.** Copy the cache first, because it shows which wrong answers went out. Then clear it. Then ask a question that many people asked while the bad version was live. The snippet shows why the last step matters.

```python
# After a rollback, which cached answers still come from the withdrawn release? No AWS calls: a stub stands in for Converse.
import hashlib, json

GOOD = {"modelId": "model-a", "prompt": "7", "guardrail": "4", "index": "2026-12-01", "temperature": 0}
BAD = {**GOOD, "prompt": "8", "guardrail": "5"}             # prompt 8 told users that refunds need no receipt
def converse(question, release):
    return "a receipt is needed" if release["prompt"] == "7" else "no receipt is needed"

def key(parts):
    return hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()[:16]

designs = {"question only": lambda q, r: key([q]),
           "question and model ID": lambda q, r: key([q, r["modelId"]]),
           "question and whole release": lambda q, r: key([q, r])}

def ask(cache, make, question, release):
    k = make(question, release)
    hit = k in cache
    if not hit:
        cache[k] = converse(question, release)
    return cache[k], "from the cache" if hit else "from the model"

for name, make in designs.items():
    cache = {}
    ask(cache, make, "Do I need a receipt for a refund?", BAD)              # while prompt 8 was live
    popular = ask(cache, make, "Do I need a receipt for a refund?", GOOD)   # after the rollback to prompt 7
    fresh = ask(cache, make, "Test 4711: is a receipt needed?", GOOD)       # what the tester types
    print(f"{name}\n   customer: {popular[0]}, {popular[1]}\n   tester:   {fresh[0]}, {fresh[1]}")
```

```text
question only
   customer: no receipt is needed, from the cache
   tester:   a receipt is needed, from the model
question and model ID
   customer: no receipt is needed, from the cache
   tester:   a receipt is needed, from the model
question and whole release
   customer: a receipt is needed, from the model
   tester:   a receipt is needed, from the model
```

The tester gets the right answer in all three designs and reports success. The customer gets it only in the last one. The model ID in the key does not help here, because the prompt changed and the model did not. The companion textbook follows such a cache for two days. Without an expiry, 93 percent of the answers still come from the withdrawn version
([roll back the model, and do not forget the cache](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#roll-back-the-model-and-do-not-forget-the-cache)).

#### Check your understanding: the stricter guardrail

You publish guardrail version 5, which blocks advice about medicines. The key of the response cache holds the question, the model ID, and the prompt version. A user asks a question about medicines that somebody else asked yesterday. What happens?

- **A.** The guardrail blocks the answer, because it checks every request to the application
- **B.** Bedrock deletes the stored answers when a new version of the guardrail is published
- **C.** The model writes a new answer, because a changed guardrail always changes the key
- **D.** Yesterday's answer goes out, because the key is the same and no model call is made

```{admonition} Answer
:class: dropdown
**D.** The question, the model, and the prompt are unchanged, so the application finds the stored answer and never calls Bedrock. The cache belongs to your application, so Bedrock does not clear it. Add the guardrail version to the key, or check stored answers with `ApplyGuardrail`.
```

### Prompt caching

Response caching reuses a whole answer. **Prompt caching** reuses part of the work of reading a prompt. Many applications send the same long prefix on every call: a system prompt, tool definitions, a policy manual, or the earlier turns of a conversation. With prompt caching, Amazon Bedrock stores the model's processed state for that prefix at a **cache checkpoint**, and later requests that start with the same prefix read it from the cache instead of processing it again ([AWS documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html)). AWS reports that this can cut input token costs by up to 90 percent for repeated context ([AWS blog](https://aws.amazon.com/blogs/machine-learning/optimizing-cost-and-latency-with-amazon-bedrock-prompt-caching/)). The model still reads the whole prompt, so the answer does not depend on whether the prefix came from the cache.

Bedrock supports two kinds. With **implicit** caching, the service reuses eligible prefixes without any change to your request. With **explicit** caching, you mark where the reusable prefix ends by adding a `cachePoint` block in the `system`, `messages`, or `tools` field of a Converse request.

```python
response = client.converse(
    modelId=MODEL_ID,
    system=[{"text": LONG_POLICY_MANUAL},          # same on every call
            {"cachePoint": {"type": "default"}}],  # cache everything above
    messages=[{"role": "user", "content": [{"text": question}]}],  # changes per call
)
usage = response["usage"]
print(usage.get("cacheWriteInputTokens", 0), usage.get("cacheReadInputTokens", 0))
```

A few rules decide whether caching pays off. Each model has a minimum prefix length per checkpoint, from 512 to 4,096 tokens depending on the model, and a limit on checkpoints per request, four for Claude models. A cache entry lives for a short time to live, five minutes by default and one hour on some models, and each hit resets the timer. The response's `cacheWriteInputTokens` and `cacheReadInputTokens` fields show whether a call wrote or read the cache. Because the match is on the prefix, put the stable content first and the changing content last; one changed character early in the prompt means a cache miss for everything after it. Prompt caching works with on-demand inference, not with batch inference.

Prompt caching is not memory. The model remembers nothing between calls; you still send the full prompt each time, and the cache only saves the cost of reading it.

### Handling long conversations

LLMs have a finite context window, and naively keeping every message causes three
problems: messages may become redundant or obsolete, costs compound (each new
message carries all the old ones), and eventually the window overflows. Two memory
strategies address this, and {ref}`Table 3.3 <tbl-3-memory>` compares them.

```{list-table} Table 3.3: Two memory strategies for long conversations
:header-rows: 1
:widths: 32 68
:name: tbl-3-memory

* - Strategy
  - How it works
* - **Conversation Buffer Window Memory**
  - Keeps only the last *k* interactions, a sliding window that prevents the
    buffer from growing without bound.
* - **Conversation Summary Memory**
  - Uses an LLM to summarize the history, preserving critical information from
    older messages while staying compact, useful for long conversations.
```

```python
memory = ConversationBufferWindowMemory(k=1)   # keep last 1 exchange
# or
memory = ConversationSummaryMemory(llm=llm)    # summarize the history
```

{ref}`Figure 3.4 <fig-bk-chat-turn>` puts response caching, prompt caching, and memory together in one turn of a chatbot.

Step 1, the user sends a new message. Step 2, the response cache checks whether the same question was asked
before, and on a hit it returns the cached answer at once, which suits deterministic questions. Step 3, on a miss, the
application builds the prompt from a long, fixed system prompt marked as a cached prefix with a cachePoint, the recent
conversation from memory, either the last k turns or a running summary that keeps the window small, and the new
message, which changes every turn. Step 4, the Bedrock Converse API returns the reply and reads the cached prefix at a
lower cost. Step 5, the application writes the exchange into memory and the reply into the cache, with an expiry
time.

```{figure} ../_static/figures/bk_chat_turn.*
:name: fig-bk-chat-turn
:alt: One chatbot turn in which a user message first checks a response cache, returns a cached answer on a hit, and on a miss builds a prompt from a cached system prefix, recent memory, and the new message, calls the Bedrock Converse API, and writes the exchange back to memory and the reply into the cache
:width: 95%
:align: center
:class: anim-fig

Figure 3.4: One chatbot turn with a response cache, conversation memory, and prompt caching
```

### Context is more than chat history

The context you put in a prompt need not be only past interactions; it can include
relevant information, external data, and human feedback. One natural extension is
**chatting with documents**, prompting with the full text of one or more
documents. But this runs straight into the LLM limitations from Module 1:
reliability and bias, the **context-window limit** (for instance, an early Nova Pro
release allowed up to 300,000 tokens), compute and memory cost, and potential
copyright issues. Feeding entire documents does not scale, which is exactly the
motivation for retrieval-augmented generation in the next chapter.

```{admonition} AWS in practice
:class: note
On Amazon Bedrock you build these chatbots from chat-optimized models (Nova,
Claude, Llama, and others) through LangChain's `langchain-aws` integration.
Bedrock also offers managed conversational features, but understanding the memory
and caching mechanics here lets you reason about cost and quality whichever path
you choose.
```

(bk-serverless-backend)=
## Keeping state: a free serverless backend with Lambda and DynamoDB

The memory classes above live inside one running program, and a notebook kernel or a Lambda function forgets them when
it stops. A chatbot that remembers a user next week needs a store outside the model and outside the process. This
section builds the smallest useful one, a zero-cost HTTP backend with **AWS Lambda** for compute and **Amazon
DynamoDB**, a NoSQL database, for state. It stores the tasks of a TODO list, and the last subsection shows how the same
table design holds chat history, RAG metadata, or feedback on model outputs.

```{admonition} Verify Free Tier terms before you build
:class: warning
AWS changed the Free Tier for accounts created on or after July 15, 2025. A new account chooses a free plan, which ends
after six months or when its credits run out, whichever comes first, or a paid plan; both start with \$100 in credits and
can earn up to \$100 more ([AWS](https://aws.amazon.com/about-aws/whats-new/2025/07/aws-free-tier-credits-month-free-plan)).
The always-free offers below apply on both plans and to older accounts. Limits and console layouts change, so confirm
them on the [AWS Free Tier page](https://aws.amazon.com/free/) and each service's pricing page, and always set a
billing alarm.
```

{ref}`Figure 3.5 <fig-bk-serverless-backend>` shows the backend you will build, numbered by the steps that follow.

Step 1 is a DynamoDB table named TodoTable, with partition key id and provisioned capacity of 5 read and 5
write units. Step 2 is an IAM role named LambdaTodoRole, which gives the function access to the table and to CloudWatch
logging. Step 3 is a Lambda function named TodoHandler, which reads and writes the table. Step 4 is a Lambda Function
URL with CORS, which exposes the function over HTTPS; its auth type NONE makes it public, so a real system should use
AWS_IAM or API Gateway. Step 5 is a client that tests the backend with curl, sending POST to add a task and GET to
list the tasks.

```{figure} ../_static/figures/bk_serverless_backend.*
:name: fig-bk-serverless-backend
:alt: A client sends POST and GET requests to a public Lambda Function URL with CORS, which invokes the TodoHandler Lambda function, which assumes the LambdaTodoRole IAM role and reads and writes the TodoTable DynamoDB table provisioned at 5 read and 5 write units
:width: 95%
:align: center
:class: anim-fig

Figure 3.5: A free serverless backend, a Lambda Function URL in front of a DynamoDB table
```

### The always-free allowances

These allowances reset every month and do not expire:

- **AWS Lambda:** 1 million requests and up to 400,000 GB-seconds of compute per month
  ([AWS](https://aws.amazon.com/free/serverless)).
- **Amazon DynamoDB:** 25 GB of storage, 25 provisioned write capacity units (WCU), and 25 provisioned read capacity
  units (RCU), which AWS says is enough for about 200 million requests a month, depending on item size
  ([DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/)). The allowance is per Region and per payer account, so
  every provisioned table and index in the Region shares it, and it covers provisioned capacity on the DynamoDB
  Standard table class, not on-demand requests.

Staying at or below those capacity units is what keeps the project free.

### Step 1: Create the DynamoDB table

The table stores the tasks. Fixed provisioned capacity at a low setting keeps it inside the always-free allowance.

1. Sign in to the **AWS Management Console**.
2. Open **DynamoDB** and click **Create table**.
3. Configure:
   - **Table name:** `TodoTable`
   - **Partition key:** `id` (type **String**)
4. Under **Table settings**, choose **Customize settings** (not Default).
5. Set **Capacity mode** to **Provisioned**.
6. Turn **Auto scaling** off for both read and write capacity, then set both **Read capacity units (RCU)** and
   **Write capacity units (WCU)** to `5`. The console turns auto scaling on by default when it creates a table
   ([AWS documentation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.html)), and a
   scaling policy could raise capacity past the free 25 units. With fixed capacity, requests beyond it are throttled
   rather than billed.
7. Click **Create table**.

### Step 2: Create an IAM role for Lambda

AWS resources cannot talk to each other without explicit permissions, so your
Lambda function needs an execution role.

1. Open the **IAM** console, go to **Roles**, and click **Create role**.
2. Trusted entity type: **AWS service**; use case: **Lambda**. Click **Next**.
3. Attach the managed policy **`AmazonDynamoDBFullAccess`** (for table access).
4. Also attach **`AWSLambdaBasicExecutionRole`** (for CloudWatch logging). Click
   **Next**.
5. Name the role `LambdaTodoRole` and click **Create role**.

```{admonition} Least privilege in production
:class: tip
`AmazonDynamoDBFullAccess` is convenient for learning but broad. For real systems,
scope the policy down to only the actions and the single table this function needs
(`dynamodb:PutItem` and `dynamodb:Scan` or `dynamodb:Query` on `TodoTable`), consistent with the
security practices in {doc}`../module-2/04-improving-security-and-safety`.
```

### Step 3: Write the Lambda function

The function handles every request: it adds a task on POST and returns all tasks on GET. First create it in the
console, then paste in the code.

1. Open the **AWS Lambda** console and click **Create function**.
2. Choose **Author from scratch** and configure:
   - **Function name:** `TodoHandler`
   - **Runtime:** Python 3.14, or 3.12 or 3.13
     ([AWS documentation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html))
   - **Permissions:** choose **Use an existing role** and select `LambdaTodoRole`.
3. Click **Create function**.
4. In the code editor, replace the placeholder with this handler, then click
   **Deploy**:

```python
import json
import boto3
import uuid

# Initialize the DynamoDB client outside the handler for reuse across invocations.
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("TodoTable")


def lambda_handler(event, context):
    try:
        # Extract the HTTP method (Lambda Function URL event shape).
        http_method = event.get("requestContext", {}).get("http", {}).get("method", "GET")

        # 1. CREATE (POST)
        if http_method == "POST":
            body = json.loads(event.get("body", "{}"))
            todo_id = str(uuid.uuid4())
            item = {
                "id": todo_id,
                "task": body.get("task", "Untitled Task"),
                "completed": False,
            }
            table.put_item(Item=item)
            return response(201, item)

        # 2. READ ALL (GET)
        elif http_method == "GET":
            scan_result = table.scan()
            return response(200, scan_result.get("Items", []))

        return response(400, {"error": "Unsupported HTTP method"})

    except Exception as e:
        return response(500, {"error": str(e)})


def response(status_code, body_content):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",  # needed for browser (CORS) calls
        },
        "body": json.dumps(body_content),
    }
```

### Test the handler before you deploy

A handler can be tested on your laptop with no AWS account. Save the handler as `todo_handler.py`, then run the
script below beside it. `unittest.mock` replaces `boto3.resource`, so the table becomes a Python dictionary and no
AWS call is made. The script sends the same event shape a function URL sends.

```python
import json
from unittest import mock

store = {}
with mock.patch("boto3.resource") as resource:      # no AWS call: the table becomes a dictionary
    table = resource.return_value.Table.return_value
    table.put_item.side_effect = lambda Item: store.__setitem__(Item["id"], Item)
    table.scan.side_effect = lambda: {"Items": list(store.values())}
    import todo_handler                              # the handler above, saved as todo_handler.py

def call(method, body=None):
    event = {"requestContext": {"http": {"method": method}}}   # the Function URL event shape
    if body is not None:
        event["body"] = json.dumps(body)
    reply = todo_handler.lambda_handler(event, None)
    return reply["statusCode"], json.loads(reply["body"])

print(call("POST", {"task": "Buy groceries"})[0])
status, items = call("GET")
print(status, [item["task"] for item in items])
print(*call("DELETE"))
```

```text
201
200 ['Buy groceries']
400 {'error': 'Unsupported HTTP method'}
```

The POST returns 201 with the new item, the GET lists the one task, and an unsupported method gets a 400 instead of a
crash.

### Step 4: Expose a free Function URL

Instead of API Gateway, use a built-in **Lambda Function URL**. It has no charge of its own; each call counts as a
Lambda request against the free allowance.

1. In the `TodoHandler` function, open the **Configuration** tab.
2. Select **Function URL** and click **Create function URL**.
3. Set **Auth type** to **NONE** (publicly accessible).
4. Under **Additional settings**, enable **Configure cross-origin resource sharing
   (CORS)** so browsers can call it.
5. Click **Save** and copy the generated URL.

Since October 2025, a new function URL needs two permissions on the function, `lambda:InvokeFunctionUrl` and
`lambda:InvokeFunction`. When you choose NONE in the console, Lambda writes both resource-based policy statements for
you; with the AWS CLI, AWS CloudFormation, or the Lambda API you must add both yourself. Deleting a NONE function URL
does not delete that policy, so remove it by hand
([AWS documentation](https://docs.aws.amazon.com/lambda/latest/dg/urls-auth.html)).

```{admonition} Auth type NONE is public
:class: warning
A `NONE` auth Function URL is open to anyone with the link. That is fine for a
learning demo, but for anything real, use **AWS_IAM** auth (or put the function
behind API Gateway with an authorizer) and never store sensitive data in a
publicly writable endpoint. CORS does not protect it: browsers enforce CORS, and curl or a bot ignores it.
```

### Step 5: Test it

Use `curl`, Postman, or a small web page. Replace the placeholder with your copied
Function URL.

**Insert a task (POST):**

```bash
curl -X POST https://YOUR-FUNCTION-URL.lambda-url.us-east-1.on.aws/ \
     -H "Content-Type: application/json" \
     -d '{"task": "Buy groceries"}'
```

Expected response:

```json
{"id": "some-random-uuid", "task": "Buy groceries", "completed": false}
```

**Retrieve all tasks (GET):**

```bash
curl https://YOUR-FUNCTION-URL.lambda-url.us-east-1.on.aws/
```

Expected response: a JSON array of all saved task objects.

### Design rules for the free tier

A few habits keep the backend fast, cheap, and inside the free allowances as it grows.

- **Avoid table scans on large datasets.** `table.scan()` reads the entire table
  and uses read capacity for every item. For production, use `table.query()` with a
  partition key (and global secondary indexes for other access patterns) so you
  read only what you need.
- **Keep items small.** DynamoDB caps each item at **400 KB**. It is built for
  structured records, not files, images, or large binaries; store those in Amazon
  S3 and keep only a reference in DynamoDB.
- **Set a short Lambda timeout.** Configure the execution timeout to about 3 to 5
  seconds so a stuck invocation cannot quietly consume your 400,000 free
  GB-seconds.
- **Add a billing alarm.** Create a CloudWatch billing alarm (or AWS Budgets alert)
  so you are notified before any accidental cost.

### From tasks to chat history

The same pattern, Lambda for logic and DynamoDB for state behind a function URL, is the backbone of many small AI
apps. To keep conversation memory instead of tasks, make the session ID the partition key and a turn number the sort
key, so one `query` returns a whole conversation in order and reads nothing else. Store the window or the running
summary from *Handling long conversations* rather than the full transcript, so items stay well under 400 KB, and add a
time-to-live attribute to expire old sessions; {doc}`04-agents` explains the epoch-seconds value it needs. The same
table design holds a feedback store for evaluating model outputs ({doc}`../module-2/01-evaluating-llms`) or a metadata
index for a RAG system ({doc}`03-retrieval-augmented-generation`). Natural extensions include **DELETE** and **PUT**
handlers, a query in place of the scan, and API Gateway with an authorizer in front of the function, or a call to it
as a tool from an agent.

#### Check your understanding: what keeps the backend free

Try this question before you open the answer. A student's backend uses a provisioned DynamoDB table at 5 read and 5
write units with auto scaling off, behind a Lambda function URL that needs no authentication and has CORS on. A bot
finds the URL and floods it with POST requests. What happens?

- **A.** Extra writes are billed at on-demand rates, and the Lambda requests are free
- **B.** Extra writes raise the table's capacity, and the bill grows along with it
- **C.** Extra writes are throttled, but each call still counts as a Lambda request
- **D.** Extra writes never arrive, because CORS stops requests from outside the site

```{admonition} Answer
:class: dropdown
**C.** Fixed provisioned capacity caps what DynamoDB will do, so extra writes are throttled, not billed at on-demand
rates, and with auto scaling off the capacity stays at 5 units. CORS is enforced by browsers, and a bot ignores it.
Lambda requests past the free million draw down credits or are billed, and the table fills with junk, so the URL needs
authentication and the account needs a billing alarm.
```

```{admonition} Attribution
:class: seealso
This walkthrough is adapted from widely shared community guides on building a free
serverless API with AWS Lambda and DynamoDB. Verify all Free Tier limits, IAM
policy names, and console steps against current AWS documentation before use.
```

## In the news

Conversational AI has moved from stateless chat toward **persistent memory**:
assistants that remember preferences across sessions, and long-context models that
hold entire documents or codebases at once. Both developments soften, but do not
eliminate, the context-window pressures in this chapter; summarization, windowing,
and retrieval remain essential for cost control even as raw context windows grow.

## Key takeaways

The points below summarize how to build and tune a conversational application.

- **A rollback includes the response cache**: put the model, prompt, guardrail, and index versions into the key, clear the old
  answers, and test with a popular question.
- **Chat models** consume a sequence of system, human, and AI messages; LangChain's
  **chat prompt templates** structure them.
- A chatbot is an **LLM + prompt template + memory**, looping retrieve, respond,
  and save.
- **Response caching** cuts cost and latency for repeated, deterministic
  queries; **prompt caching** reuses a long, stable prompt prefix across calls
  and bills cached reads at a much lower rate.
- Long conversations need **window** or **summary** memory; stuffing whole
  documents into the prompt does not scale, motivating RAG.
- Memory that must outlive a process needs a store: **Lambda** behind a function URL with a **provisioned DynamoDB**
  table costs nothing within the always-free allowances, but a NONE auth URL is public, so use AWS_IAM auth or an
  authorizer for anything real.

Next, we ground models in external data with retrieval-augmented generation.
