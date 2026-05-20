from healthllm_database_connection import health_engine
from healthllm_models import Base

def initialize_tables():
    Base.metadata.create_all(bind=health_engine)

if __name__ == "__main__":
    initialize_tables()
