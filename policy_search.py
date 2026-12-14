
import re
from pdf_reader import load_all_policies


def search_policies(question, top_k=3):

    policies = load_all_policies()

    question_words = set(re.findall(r"\w+", question.lower()))

    results = []

    for file_name, content in policies.items():

        # Create larger chunks instead of individual lines
        chunks = [
            content[i:i + 700]
            for i in range(0, len(content), 500)
        ]

        for chunk in chunks:

            chunk_words = set(
                re.findall(r"\w+", chunk.lower())
            )

            score = len(question_words.intersection(chunk_words))

            if score > 0:
                results.append(
                    (score, file_name, chunk.strip())
                )

    results.sort(key=lambda x: x[0], reverse=True)

    return results[:top_k]


if __name__ == "__main__":

    question = input("Ask a RideWise policy question: ")

    results = search_policies(question)

    for score, file_name, chunk in results:

        print("\nSource:", file_name)
        print("Relevance score:", score)
        print("Content:", chunk)
