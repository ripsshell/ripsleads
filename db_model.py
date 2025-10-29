from sqlalchemy import create_engine, Column, String, Integer, Text, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

Base = declarative_base()
DBSession = None

def init_db(db_url):
    global DBSession
    engine = create_engine(db_url)
    Base.metadata.create_all(engine)
    DBSession = sessionmaker(bind=engine)()

class Lead(Base):
    __tablename__ = "leads"
    id = Column(String, primary_key=True)
    email = Column(String)
    normalized_email = Column(String)
    source_url = Column(String)
    snippet = Column(Text)
    page_title = Column(String)
    discovered_at = Column(DateTime)
    deliverability_score = Column(Integer)
    enrichment = Column(Text)
    extraction_method = Column(String)
    raw_html_reference = Column(String)
    legal_flag = Column(String)
    workspace_id = Column(String)

    @classmethod
    def from_dict(cls, d):
        return cls(
            id=d.get("normalized_email") + "|" + d.get("source_url"),
            email=d.get("email"),
            normalized_email=d.get("normalized_email"),
            source_url=d.get("source_url"),
            snippet=d.get("snippet"),
            page_title=d.get("page_title"),
            discovered_at=datetime.datetime.fromisoformat(d.get("discovered_at")),
            deliverability_score=d.get("deliverability_score"),
            enrichment=str(d.get("enrichment")),
            extraction_method=d.get("extraction_method"),
            raw_html_reference=d.get("raw_html_reference"),
            legal_flag=d.get("legal_flag"),
            workspace_id=d.get("workspace_id"),
        )

class RawHTML(Base):
    __tablename__ = "raw_html"
    url = Column(String, primary_key=True)
    html = Column(Text)
    timestamp = Column(Float)
