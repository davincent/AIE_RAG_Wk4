## Description of the document you selected

I selected the a PDF of my car's User's Manual.


---

## 5 important questions and answers

### 1. What happens when the document contains technical jargon or domain-specific terminology that wasn't in the sentence transformer's training data?

Sentence-transformer embeddings don’t fail completely on unknown jargon — they approximate based on subwords + context — but without domain adaptation, they can misrepresent fine-grained distinctions.


---

### 2. How does FAISS IndexFlatL2 perform similarity search and what distance metric does it use?

FAISS IndexFlatL2 uses brute-force search with the L2 (Euclidean) distance metric. It compares each query vector against every vector in the dataset to find exact nearest neighbors.

---

### 3. What is the purpose of chunk overlap in text splitting and how does it affect retrieval quality?

Chunk overlap refers to having shared content between adjacent text chunks when splitting documents for retrieval systems. 

---

### 4. How does the prompt design influence the quality of AI-generated answers in this RAG system?

Prompt design is crucial for RAG system quality as it determines how the AI interprets retrieved context and generates responses. The prompt essentially serves as the "instruction manual" that determines how effectively the AI leverages retrieved information to generate helpful, accurate responses.

---

### 5. What are the trade-offs between chunk size and retrieval accuracy in this implementation?

Chunk size in RAG systems involves balancing precision versus context: smaller chunks (100-300 tokens) provide more precise, focused matches and faster processing but risk fragmenting important context and relationships across boundaries, while larger chunks (800-1500+ tokens) preserve complete context and improve recall but dilute relevance with potentially irrelevant content and slower processing.

---

## 3 Questions and Answer Quality

**Your question:** What is the maximum hauling capacity?
**Answer:** The maximum hauling capacity is 650 lbs.


**Your question:** What is the fuel tank capacity?
**Answer:** The fuel tank capacity is 15.3 US gallons or 58 liters.

I actually thought it was 10 US gallons. You learn something new everyday!


**Your question:** What is the total trailer weight?
**Answer:** The total trailer weight is the maximum allowable weight of the trailer, which must not exceed 1,000 lbs (450 kg) or more.



To test what happens when I change the chunk size and overlap size, I asked the RAG model to "Tell me about the required maintanance Honda CR-V", which is something I know the Wikipedia article had a section on.

**Chunk size = 1000**
**Overlap = 500**

**Answer:** The required maintenance for the Honda CR-V includes using Honda genuine parts and fluids when maintaining and servicing the vehicle. It is recommended to follow the Maintenance MinderTM system, which will display messages on the information display when the engine oil life is less than 15%. Basic maintenance tasks such as inspection, oil check, adding engine oil, and other maintenance items under the hood should be performed following the procedures and precautions outlined in the owner's manual.

**Chunk size = 500**
**Chunk overlap = 100**

**Answer:** The use of Honda genuine parts and fluids is recommended when maintaining and servicing your Honda CR-V. It is advised not to modify your vehicle or use non-Honda components that can affect its handling, stability, and reliability. Always ensure that all equipment is properly installed and maintained, meeting federal, state, province, territory, and local regulations. Honda Genuine accessories are recommended to avoid affecting overall vehicle performance.


**Chunk size = 100**
**Chunk overlap = 50**

**Answer:** I don't know

Using too small of chunks appeared to hinder the pefromance greatly to the point it could not answer the question, likely because all of the data was too fragmented. Larger chunk sizes presented some useful and more specific information related to the Maintence Minder System which is how the user will be prompted by the vehicle to conduct an oil change.

