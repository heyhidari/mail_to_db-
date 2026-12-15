from unittest import mock
from helper_objects import Escuela
import builtins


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
    # Fake a sender data and get nothing back result
    esc = Escuela("FCA", "Maestria", "Fiscal", "20-11-2026", 10, "Edgard Huerta")
    
    # Mock Database
    mock_db = mock.MagicMock()

    def test_Escuela_new_siglas_and_escuela(self):
        # Mock Collections Find One Method
        self.mock_db.escuelas.find_one.side_effect = [None, None]    # No encuentra siglas ni nombre
        self.mock_db.carreras.find_one.return_value = None           # No encuentra la carrera
        self.mock_db.mesas.find_one.return_value = {"_id": "mesa10"}

        # Mock input answers to method data_integrity_and_validation()
        mock_input_answers =    ["FACULTAD DE CONTADURIA Y ADMINISTRACION", # Nombre de la Facultad
                                "y",  # Verifica el nombre de carrera
                                "y",  # Verifica el grado académico
                                "10"  # Ingresa el número de mesa
                                ]

        # Call to mock_input_answers
        def input_mock(prompt):
            return mock_input_answers.pop(0)

        # Patch builtins.input
        with mock.patch.object(builtins,"input",input_mock):
            result = self.esc.data_integrity_and_validation(self.mock_db)

        # Assertions: New Siglas and Facultad, nombre de Facultad, _id de la mesa
        assert result == [True, True, True]
        assert self.esc._edit_escuela_nombre == "FACULTAD DE CONTADURIA Y ADMINISTRACION"
        assert self.esc._edit_carrera_mesaSG == "mesa10"


    def test_Escuela_new_siglas_old_escuela_wrong_carrera(self):
        # Mock Collections Find One Method
        self.mock_db.escuelas.find_one.side_effect = [None, {"nombre": "FACULTAD DE CONTADURIA Y ADMINISTRACION"}]    # No encuentra siglas, pero sí nombre
        self.mock_db.carreras.find_one.return_value = None           # No encuentra la carrera
        self.mock_db.mesas.find_one.return_value = {"_id": "mesa10"}

        # Mock input answers to method data_integrity_and_validation()
        mock_input_answers =    ["FACULTAD DE CONTADURIA Y ADMINISTRACION", # Nombre de la Facultad
                                "n",  # Verifica el nombre de carrera y niega
                                "CIENCIAS DE LA ADMINISTRACION", # Ingresa el verdader nombre de la carrera
                                "y", # Verifica nuevamente el nombre de carrera y acepta
                                "y",  # Verifica el grado académico
                                "10"  # Ingresa el número de mesa
                                ]

        # Call to mock_input_answers
        def input_mock(prompt):
            return mock_input_answers.pop(0)

        # Patch builtins.input
        with mock.patch.object(builtins,"input",input_mock):
            result = self.esc.data_integrity_and_validation(self.mock_db)

        # Assertions: New Siglas but no Facultad, nombre de Facultad, _id de la mesa
        assert result == [True, False, True]
        assert self.esc._edit_escuela_nombre == "FACULTAD DE CONTADURIA Y ADMINISTRACION"
        assert self.esc._edit_carrera_mesaSG == "mesa10" 