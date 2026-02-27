from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column


engine = create_engine(url="sqlite:///ch_request.db")

session = sessionmaker(engine)


class Base(DeclarativeBase):
    pass


class ChatRequests(Base):
    __tablename__ = "chat_requests"

    id: Mapped[int] = mapped_column(primary_key=True)
    ip_address: Mapped[str] = mapped_column(index=True)
    prompt: Mapped[str]
    response: Mapped[str]


def get_user_requests(ip_addres: str) -> list[ChatRequests]:
    with session() as new_session:
        query = select(ChatRequests).filter_by(ip_address=ip_addres)
        res = new_session.execute(query)
        return res.scalars().all()


def add_request_data(ip_addres: str, prompt: str, response: str) -> None:
    with engine.begin() as new_session:
        new_request = ChatRequests(
            ip_address=ip_addres,
            prompt=prompt,
            response=response,
        )
        new_session.add(new_request)
        new_session.commit()