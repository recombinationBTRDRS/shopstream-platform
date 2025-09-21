# microservices/user-service/app/core/database.py
import logging
from contextlib import asynccontextmanager, contextmanager
from typing import AsyncGenerator, Generator, Optional

from sqlalchemy.ext.asyncio import (
    create_async_engine, AsyncSession, async_sessionmaker
)
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from sqlalchemy.pool import NullPool

from app.core.settings import settings

logger = logging.getLogger(__name__)
Base = declarative_base()

class DatabaseManager:
    def __init__(self):
        # Async engine
        self.async_engine = create_async_engine(
            settings.database_url,
            echo=settings.debug,
            poolclass=NullPool,
            future=True
        )
        logger.info(f"[DB] Async engine created: {settings.database_url}")

        self.async_session_factory = async_sessionmaker(
            self.async_engine,
            class_=AsyncSession,
            expire_on_commit=False
        )

        # Sync engine (for Alembic or scripts)
        if settings.database_url_sync:
            self.sync_engine = create_engine(
                settings.database_url_sync,
                echo=settings.debug,
                poolclass=NullPool,
                future=True
            )
            logger.info(f"[DB] Sync engine created: {settings.database_url_sync}")

            self.sync_session_factory = sessionmaker(
                self.sync_engine,
                class_=Session,
                expire_on_commit=False
            )
        else:
            self.sync_engine = None
            self.sync_session_factory = None

    async def get_async_session(self) -> AsyncGenerator[AsyncSession, None]:
        async with self.async_session_factory() as session:
            try:
                yield session
            except Exception as e:
                logger.error(f"[DB] Async session rollback due to error: {e}")
                await session.rollback()
                raise
            finally:
                await session.close()

    @contextmanager
    def get_sync_session(self) -> Generator[Session, None, None]:
        if not self.sync_session_factory:
            raise RuntimeError("Sync session factory not configured")
        session = self.sync_session_factory()
        try:
            yield session
        except Exception as e:
            logger.error(f"[DB] Sync session rollback due to error: {e}")
            session.rollback()
            raise
        finally:
            session.close()

    async def dispose(self):
        await self.async_engine.dispose()
        if self.sync_engine:
            self.sync_engine.dispose()

    def get_base(self):
        return Base

    def get_engine(self, sync: bool = False):
        return self.sync_engine if sync else self.async_engine

db = DatabaseManager()