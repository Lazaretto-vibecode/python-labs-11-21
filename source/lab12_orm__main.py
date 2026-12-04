from sqlalchemy import create_engine, String, Boolean, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

class Base(DeclarativeBase):
    pass

class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    done: Mapped[bool] = mapped_column(Boolean, default=False)

engine = create_engine("sqlite:///tasks.db")
Base.metadata.create_all(engine)
with Session(engine) as session:
    task = Task(title="Изучить ORM")
    session.add(task)
    session.commit()
    for item in session.scalars(select(Task)):
        print(item.id, item.title, item.done)
    task.done = True
    session.commit()
    session.delete(task)
    session.commit()
