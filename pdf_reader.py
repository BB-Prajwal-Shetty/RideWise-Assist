
import pymupdf
import os

POLICY_FOLDER = (
    r"C:\Users\Prajwal B B\OneDrive\Desktop"
    r"\Neostats Hackathon AI Usecase 6"
    r"\Neostats Hackathon AI Usecase"
)

POLICY_FILES = [
    "01_Rental_Agreement_and_Terms.pdf",
    "02_Cancellation_and_Refund_Policy_v1.pdf",
    "03_Cancellation_and_Refund_Policy_v2.pdf",
    "04_Late_Return_and_Damage_Penalty_Schedule.pdf",
    "05_EV_User_Guide_and_FAQ.pdf"
]


def read_pdf(file_path):
    document = pymupdf.open(file_path)

    text = ""

    for page_number, page in enumerate(document):
        page_text = page.get_text()
        text += f"\nPage {page_number + 1}:\n{page_text}"

    document.close()

    return text


def load_all_policies():
    policies = {}

    for file_name in POLICY_FILES:

        file_path = os.path.join(POLICY_FOLDER, file_name)

        if os.path.exists(file_path):
            policies[file_name] = read_pdf(file_path)
        else:
            print("File not found:", file_name)

    return policies


if __name__ == "__main__":

    policies = load_all_policies()

    print("\nTotal PDFs loaded:", len(policies))

    for file_name, content in policies.items():
        print("\nDocument:", file_name)
        print("Characters extracted:", len(content))
