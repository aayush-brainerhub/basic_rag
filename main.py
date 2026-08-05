import os
import sys
import argparse

# Reconfigure stdout to support UTF-8 characters on Windows consoles
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

# Add current directory to path to ensure imports work correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


def run_ingestion():
    from app.ingestion.vector_store import ingest_documents_pipeline
    print("=" * 60)
    print("🚀 STARTING DOCUMENT INGESTION PIPELINE")
    print("=" * 60)
    print("Scanning 'data/documents' directory for files to ingest...")
    try:
        count = ingest_documents_pipeline()
        print("\n" + "=" * 60)
        print(f"✅ Ingestion complete! Successfully indexed {count} chunks.")
        print("=" * 60)
    except Exception as e:
        print(f"❌ Error during ingestion: {e}")


def run_chat():
    from app.rag import RAG
    print("=" * 60)
    print("🤖 STARTING INTERACTIVE RAG CLI CHAT")
    print("=" * 60)
    print("Initializing LangGraph pipeline (loading database and LLM model)...")
    
    try:
        rag = RAG()
        print("\nReady! Ask questions about your ingested documents.")
        print("Type 'exit' or 'quit' to close the session.\n")
        
        while True:
            try:
                question = input("\nAsk a question: ")
                if question.strip().lower() in ["exit", "quit"]:
                    print("\nExiting chat. Goodbye!")
                    break
                if not question.strip():
                    continue
                
                print("Thinking...")
                answer = rag.ask(question)
                print(f"\nAnswer:\n{answer}")
                print("-" * 40)
            except KeyboardInterrupt:
                print("\nExiting chat. Goodbye!")
                break
    except Exception as e:
        print(f"❌ Error initializing RAG: {e}")


def run_single_query(question: str):
    from app.rag import RAG
    print(f"Querying: '{question}'...")
    try:
        rag = RAG()
        answer = rag.ask(question)
        print(f"\nAnswer:\n{answer}")
    except Exception as e:
        print(f"❌ Error during query: {e}")


def run_api():
    import uvicorn
    from app.config import settings
    print("=" * 60)
    print(f"🌐 STARTING REST API SERVER")
    print("=" * 60)
    print(f"Host: {settings.HOST}")
    print(f"Port: {settings.PORT}")
    print("Press Ctrl+C to stop the server.")
    print("=" * 60)
    try:
        uvicorn.run("app.api.main:api", host=settings.HOST, port=settings.PORT, reload=True)
    except Exception as e:
        print(f"❌ Error starting server: {e}")


def run_tests():
    print("=" * 60)
    print("🔬 RUNNING PIPELINE VERIFICATION TESTS")
    print("=" * 60)
    import subprocess
    result = subprocess.run([sys.executable, "tests/test_pipeline.py"])
    if result.returncode == 0:
        print("\n✅ Verification successful! All modules and helper functions are verified.")
    else:
        print("\n❌ Verification failed. Please check the error outputs above.")


def main():
    parser = argparse.ArgumentParser(
        description="RAG LangGraph Pipeline - Command Line Interface"
    )
    subparsers = parser.add_subparsers(dest="command", help="Subcommand to run")

    # Ingest command
    subparsers.add_parser("ingest", help="Run ingestion pipeline on data/documents")

    # Chat command
    subparsers.add_parser("chat", help="Start an interactive CLI chat session")

    # Query command
    query_parser = subparsers.add_parser("query", help="Run a single one-off question against the RAG pipeline")
    query_parser.add_argument("question", type=str, help="The query/question to ask")

    # API command
    subparsers.add_parser("api", help="Start the FastAPI web server")
    subparsers.add_parser("serve", help="Start the FastAPI web server (alias for 'api')")

    # Test command
    subparsers.add_parser("test", help="Verify module imports and helper definitions")

    args = parser.parse_args()

    if args.command == "ingest":
        run_ingestion()
    elif args.command == "chat":
        run_chat()
    elif args.command == "query":
        run_single_query(args.question)
    elif args.command in ["api", "serve"]:
        run_api()
    elif args.command == "test":
        run_tests()
    else:
        # Interactive mode / Menu
        print("\n" + "=" * 60)
        print("          🌟 RAG LANGGRAPH PIPELINE CONTROL CENTER 🌟          ")
        print("=" * 60)
        print("Select an option below to start:")
        print("  [1] Start Interactive Chat CLI")
        print("  [2] Run Document Ingestion (data/documents -> vector_db)")
        print("  [3] Start FastAPI REST Web Server")
        print("  [4] Run Module Verification Tests")
        print("  [5] Exit")
        print("=" * 60)
        
        try:
            choice = input("Enter choice (1-5): ").strip()
            if choice == "1":
                run_chat()
            elif choice == "2":
                run_ingestion()
            elif choice == "3":
                run_api()
            elif choice == "4":
                run_tests()
            elif choice == "5":
                print("Goodbye!")
            else:
                print("Invalid choice. Exiting.")
        except KeyboardInterrupt:
            print("\nExiting.")


if __name__ == "__main__":
    main()
