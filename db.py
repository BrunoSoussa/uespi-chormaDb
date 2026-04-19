import chromadb
import uuid
from typing import List, Optional, Dict, Any

class ChromaDBManager:
    def __init__(self, db_directory: str = "./my_vector_db", collection_name: str = "my_files") -> None:
        """
        Initializes the connection with ChromaDB.
        """
        self.client = chromadb.PersistentClient(path=db_directory)
        self.collection = self.client.get_or_create_collection(name=collection_name)
        print(f"Database initialized. Collection '{collection_name}' is ready.")

    def save_texts(self, texts: List[str], file_name: str) -> None:
        
        if not texts:
            print("The text list is empty.")
            return
        
        ids: List[str] = [str(uuid.uuid4()) for _ in range(len(texts))]
        metadata_list: List[Dict[str, str]] = [{"file": file_name} for _ in range(len(texts))]
        
        self.collection.add(
            documents=texts,
            metadatas=metadata_list, 
            ids=ids
        )
        print(f"{len(texts)} text chunks from file '{file_name}' successfully saved!")

    def search(self, search_text: str, n_results: int = 3, file_filter: Optional[str] = None) -> Dict[str, Any]:
        
        where_filter: Optional[Dict[str, str]] = {"file": file_filter} if file_filter else None

        results: Dict[str, Any] = self.collection.query(
            query_texts=[search_text],
            n_results=n_results,
            where=where_filter,
            include=["documents", "metadatas", "distances"]
        )
        
        return results

