from sentence_transformers import SentenceTransformer, util
import dotenv
dotenv.load_dotenv()

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


# def main():  EMBEDDINGS without query 
#     sentence = ["This is a good person",
#                 "that is Happy dog",
#                 "This is very happy man",
#                 "Today is a Sunny day"]

#     embeddings=model.encode(sentence)
#     print(embeddings)
#     print(embeddings.shape)


# #EMBEDDINGS WITH QUERY  using Cosine
# def find_closest (query,sentences):
#     embeddings = model.encode(sentences)
#     query_embeddings = model.encode(query)
#     closest_index = 0
#     closest_score = -1

#     for index , vector in enumerate(embeddings):
#         similarity = util.cos_sim(vector,query_embeddings).item()

#         if similarity > closest_score:
#             closest_score = similarity
#             closest_index = index
#         return sentences[closest_index]


# def main():
#     sentences = [  "Thanku dear mam You have doen a great JOb!",
#     "We Just love your mehendi work or heena work.",
#     "Please tell us the Tip for Mehendi or heena ."
#     ]
#     embeddings =model.encode(sentences)

#     #User query
#     query = "How much  the customers are satisfied with her work"

#     query_embedding = model.encode(query)

#     # compte cosine similairty socre
#     results = util.semantic_search(query_embedding,embeddings,top_k=3)[0]
#     print(results)

designs = [
    "Minimal Arabic Mehendi with a thin vine pattern on fingers,good for small hands.",
    "Full hand bridal mehendi with intricate floral jaal,peacock motifs,dense detailing.",
    "Simple bridal mehendi with a small floral motif on the back of the palm and light finger work",
    "Traditionally Rajasthan bridal design with elephants , doli,dulha - dulhan figures.",
    "Modern geometric mehendi with 3 d pattern ,suitable for festivals, events",
    "Tiny Tattoo-style mehendi for boys or unisex  for casual occasions "
]

def search_designs(query ):
    designs_embedding = model.encode(designs)
    query_embedding = model.encode(query)
    hits = util.semantic_search(query_embedding, designs_embedding,top_k=3)[0]
    return [(designs[h["corpus_id"]], round(h["score"], 3)) for h in hits]



def main():
    query = "Simple  mehendi tatoo for a boy or unisex"
    for text, score in search_designs(query):
        print(f"{score} {text}")


if __name__ == "__main__":
    main()
