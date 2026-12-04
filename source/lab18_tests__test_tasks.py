import pytest
from unittest.mock import Mock
from task_service import TaskService

@pytest.fixture
def service():
    return TaskService()

@pytest.mark.parametrize("title", ["", "   ", "\n"])
def test_empty_title(service, title):
    with pytest.raises(ValueError):
        service.add(title)

def test_add(service):
    assert service.add("  Купить книгу  ") == {"title": "Купить книгу", "done": False}

def test_complete(service):
    service.add("Тест")
    service.complete(0)
    assert service.tasks[0]["done"] is True

def test_delete(service):
    service.add("Тест")
    assert service.delete(0)["title"] == "Тест"
    assert service.tasks == []

def test_missing_index(service):
    with pytest.raises(IndexError):
        service.complete(0)

def test_notify(service):
    sender = Mock()
    service.add("Тест")
    service.notify(sender)
    sender.assert_called_once_with("Задач: 1")
