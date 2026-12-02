# Lanza las pruebas con unittest; quita la línea con el tiempo, que cambia en cada ejecución
python -m unittest -v test_avisador 2>&1 | grep -v "^Ran "
