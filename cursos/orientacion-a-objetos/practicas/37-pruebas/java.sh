# Compila el código y las pruebas y las lanza con JUnit; quita la línea con el tiempo, que cambia en cada ejecución
javac -d /tmp/clases -cp /junit.jar Avisador.java AvisadorTest.java &&
  java -jar /junit.jar execute --class-path /tmp/clases --select-class AvisadorTest \
    --disable-banner --disable-ansi-colors --details=tree 2>&1 | grep -v "finished after"
