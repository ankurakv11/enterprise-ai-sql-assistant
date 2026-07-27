from app.llm.factory import LLMFactory


def test_llm_connection():
    llm = LLMFactory.create()

    response = llm.generate("Reply with exactly: Enterprise AI SQL Assistant")

    assert response.strip() == "Enterprise AI SQL Assistant"
