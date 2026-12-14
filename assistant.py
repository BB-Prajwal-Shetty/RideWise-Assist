
from ai_engine import answer_policy_question
from database_ai import answer_database_question


def get_answer(question):

    question_lower = question.lower()

    database_keywords = [
        "how many customers",
        "how many vehicles",
        "how many bookings",
        "pending kyc",
        "verified customers",
        "rejected kyc",
        "total revenue",
        "payment",
        "booking records",
        "customer records",
        "vehicle records",
        "damage reports"
    ]

    for keyword in database_keywords:
        if keyword in question_lower:
            return answer_database_question(question)

    return answer_policy_question(question)


if __name__ == "__main__":

    while True:
        question = input("\nAsk RideWise Assist: ")

        if question.lower() == "exit":
            break

        answer = get_answer(question)

        print("\nRideWise Assist:")
        print(answer)
