from openai import OpenAI
from neo4j import GraphDatabase
from Config import neo4j_uri, neo4j_pass, neo4j_user, api_key

client = OpenAI(api_key=api_key)

driver = GraphDatabase.driver(
    neo4j_uri,
    auth=(neo4j_user, neo4j_pass),
)


def retriever(question):
    embedding = client.embeddings.create(
        model="text-embedding-3-small",
        input=question
    ).data[0].embedding

    query = """
    CALL db.index.vector.quesryNodes(
    'chunk_index',
    3,
    $embedding
    )
    YIELD node, score

    RETURN node.text AS text, score
    """

    with driver.session() as session:
        result = session.run(
            query=query,
            embedding=embedding
        )

        context = "\n".join(
            [
                record['text']
                for record in result
            ]
        )
    return context