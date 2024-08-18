# NLP Crypto Assistant API Documentation

The assistant components expose standard internal Python APIs for integration.

## NLPPipeline
* `initialize()`: Loads the models asynchronously.
* `parse_intent_async(text)`: Receives transcription and returns a SpaCy doc.
* `extract_transaction_details(doc)`: Extracts metadata payload.

## DatabaseClient
* `connect()`: Connects to MongoDB server.
* `insert_transaction_intent(payload)`: Inserts a document.
* `insert_with_retry(payload)`: Handles reconnection retries automatically.
* `enforce_immutability()`: Sets validator schemas in MongoDB.
