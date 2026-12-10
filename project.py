from google import genai
import numpy as np

client = genai.Client()

documents = [
  "Refund requests are allowed within 7 days",
  "Python classes happen monday to friday",
  "Students get 3 interview opportunities",
  "Course access is available for 6 months"
]


question = "Can i get my money back after 5 days."

document_vector = []

# Document embeddings
for document in documents:
  result = client.models.embed_content(
    model="gemini-embedding-2",
    contents=document
  )

  vector = result.embeddings[0].values
  document_vector.append(vector)

# Question embeddings
question_result = client.models.embed_content(
    model="gemini-embedding-2",
    contents=question
  )

question_vector = question_result.embeddings[0].values

#Cosine similarity
def cosine_similarity(a,b):
  a = np.array(a)
  b = np.array(b)

  return np.dot(a,b) / (
    np.linalg.norm(a)*np.linalg.norm(b)
  )

scores = []


#Compring question with documents
for vector in document_vector:
  score = cosine_similarity(
    question_vector,
    vector
  )
  scores.append(score)


best_index = np.argmax(scores)
best_doc = documents[best_index]

print(best_doc)

# Send retrieved chunk to LLM

prompt = f"""
Answer the question using only the context below.document

Context:
{best_doc}

Question:
{question}
"""

# Generate final answer

response = client.models.generate_content(
  model="gemini-3.5-flash-lite",
  contents=prompt
)

print('\nFinal Answer: ')
print(response.text)

