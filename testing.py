from unittest import mock
from helper_objects import Escuela
from db.db_connection import db, myClient


class Test_Escuela_methods:
    def test_Escuela_is_empty(self):
        esc = Escuela("", "Maestria", "Fiscal", "20-11-2026", 10, "Edgard Huerta")
        assert esc.is_sender_empty() == True


    def test_Escuela_is_not_empty(self):
        esc = Escuela("FCA", "Maestria", "Fiscal", "20-11-2026", 10, "Edgard Huerta")
        assert esc.is_sender_empty() == False


    def test_Escuela_is_empty_calls_mod_sender(self):
        esc = Escuela("", "Maestria", "Fiscal", "20-11-2026", 10, "Edgard Huerta")
        
        with mock.patch("builtins.input", lambda *args, **kwargs:"FCA"):
            result = esc._Escuela__mod_sender("_siglas")
            assert result == "Se modificó _siglas con el valor: FCA"
            assert esc._siglas == "FCA"

class Test_Escuela_data_integrity:
    # Mocking a MongoDB connection, database and. collection for testing
    @mock.patch(myClient)
    def test_Escuela_exists(mock_client):

        # Mock Database and Collection
        mock_db = mock.MagicMock()
        mock_collection = mock.MagicMock()

        # Mock the client
        mock_client.return_value.__getitem__.return_value = mock_db
        mock_db.__getitem__.return_value = mock_collection

        # Mock the find a Escuela and get nothing back result
        esc = Escuela()

        # Call the function to test TBD
        result = function_to_be_tested("FCA")

        # Assertions
        assert result == None
        mock_collection.find_one.assert_called_once_with({"siglas": "FCA"})