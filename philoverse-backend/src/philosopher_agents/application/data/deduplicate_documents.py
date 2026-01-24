import re
from typing import List, Tuple

from philosopher_agents.config import settings
from langchain_core.documents import Document

from loguru import logger

from datasketch import MinHash, MinHashLSH


def deduplicate_documents(documents : List[Document], threshold :float = 0.7) -> List[Document]:
    """
    Remove duplicate documents from a list based on content similarity.

    Uses MinHash algorithm to identify similar documents and removes duplicates
    based on the specified similarity threshold.

    Args:
        documents: List of documents to deduplicate.
        threshold: Similarity threshold to consider documents as duplicates.
            Value between 0.0 and 1.0, where higher values require more similarity.

    Returns:
        List of documents with duplicates removed.
    """
    if not documents:
        return []

    duplicates = find_duplicates(documents, threshold)

    logger.info(
        f"{len(duplicates)}/{len(documents)} documents are duplicates.Removing duplicates..."
    )


    indices_to_remove = set()

    for doc_1,doc_2,_ in duplicates:

        # Keeping the document with more content
        if len(documents[doc_1].page_content) > len(documents[doc_2].page_content):
            indices_to_remove.add(doc_2)
        else:
            indices_to_remove.add(doc_1)

    return [doc for i , doc in enumerate(documents) if i not in indices_to_remove]



def find_duplicates(documents : List[Document], threshold :float = 0.7, number_of_permutations : int = int(settings.RAG_CHUNK_SIZE * 0.5)) -> List[Tuple[int, int, float]]:
    """
    Find duplicate documents using MinHash algorithm.

    Creates MinHash signatures for each document and uses Locality Sensitive Hashing (LSH)
    to efficiently find similar document pairs.

    Args:
        documents: List of documents to check for duplicates.
        threshold: Similarity threshold (0.0-1.0) to consider documents as duplicates.
            Higher values require more similarity between documents.
        number_of_permutations: Number of permutations for MinHash. Higher values provide more
            accurate similarity estimates but require more computation.

    Returns:
        List of tuples containing (doc_index1, doc_index2, similarity_score)
        for document pairs that exceed the similarity threshold.
    """
    if not documents:
        return []


    minhashes = []

    for doc in documents:
        minhash = MinHash(num_perm=number_of_permutations)

        text = doc.page_content.lower()
        words = re.findall(r"\w+", text)

        for i in range(len(words) - 3):
            shingle = " ".join(words[i:i + 3])
            minhash.update(shingle.encode("utf-8"))
        
        minhashes.append(minhash)
    
    # Find similar document pairs using LSH (Locality Sensitive Hashing)
    lsh = MinHashLSH(threshold=threshold, num_perm=number_of_permutations)

    # Add documents to LSH index
    for i, minhash in enumerate(minhashes):
        lsh.insert(i, minhash)

    
    duplicates = []

    for i, minihash in enumerate(minhashes):
        similar_docs = lsh.query(minihash)

        similar_docs = [j for j in similar_docs if j != i]

        for j in similar_docs:
            similarity = minhashes[i].jaccard(minhashes[j])

            if similarity >= threshold:
                pair = tuple(sorted((i,j)))
                duplicate_info = (*pair,similarity)
                if duplicate_info not in duplicates:
                    duplicates.append(duplicate_info)

    return duplicates

