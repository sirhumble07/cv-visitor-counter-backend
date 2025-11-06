import types
from unittest.mock import patch, MagicMock
import function_app.VisitorCounter.__init__ as vc

class FakeEntity(dict):
    pass

def test_increment_when_exists(monkeypatch):
    fake_table = MagicMock()
    fake_entity = FakeEntity({"PartitionKey":"counter","RowKey":"resume","count": 7})
    fake_table.get_entity.return_value = fake_entity

    monkeypatch.setenv("COSMOS_TABLE_ENDPOINT", "https://x/")
    monkeypatch.setenv("COSMOS_TABLE_CONN", "fakekey")
    monkeypatch.setenv("COSMOS_TABLE_NAME", "visitors")

    with patch.object(vc, "_get_table_client", return_value=fake_table):
        req = MagicMock()
        res = vc.main(req)
        assert res.status_code == 200
        assert b'"count": 8' in res.get_body()

def test_create_when_missing(monkeypatch):
    fake_table = MagicMock()
    fake_table.get_entity.side_effect = Exception("NotFound")

    monkeypatch.setenv("COSMOS_TABLE_ENDPOINT", "https://x/")
    monkeypatch.setenv("COSMOS_TABLE_CONN", "fakekey")
    monkeypatch.setenv("COSMOS_TABLE_NAME", "visitors")

    with patch.object(vc, "_get_table_client", return_value=fake_table):
        req = MagicMock()
        res = vc.main(req)
        assert res.status_code == 200
        assert b'"count": 1' in res.get_body()
