from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:esGJeYlmdUDRZpvXfrsQPuPMBVjSqmav@maglev.proxy.rlwy.net:10152/railway" 
engine = create_engine(
    DATABASE_URL, 
    connect_args={"sslmode": "require"}
)
SessionLo = sessionmaker(autocommit = False, autoflush= False, bind=engine)

Base = declarative_base()

try:
    with engine.connect() as conn:
        print("✅ Conexión a Supabase exitosa")
except Exception as e:
    print("❌ Error conectando a Supabase:", e)