# Preguntas promoción- árboles

## 1. una estructura tipo árbol
A. siempre tiene eficiencia de búsqueda logarítmica
B. algunas veces tiene eficiencia de búsqueda constante
C. si es B+ algunas veces tienen eficiencia de búsqueda logarítmica
D. algunas de las anteriores
E. ninguna de las anteriores

## 2. un B\*
A. se construye de manera similar a un árbol binario, salvo que en todos los nodos cabe más de un elemento
B. se construye de manera similar a un árbol B
C. puede ser la estructura superior de un árbol B+
D. algunas
E. ninguna

## 3. un índice implementado con una lista invertida
A. debe proveer acceso rápido (eficiente) a un registro
B. puede proveer a acceso rápido (eficiente) a un registro
C. debe proveer acceso secuencial rápido a todos los archivos
D. puede proveer acceso secuencial rápido a todos los registros
E. todas
F. algunas
G. ninguna

## 4. sea un árbol B de orden 100, el nodo X tiene 49 elementos, si se borra un elemento en dicho nodo
A. solo se borra el elemento
B. se produce underflow y se deben concatenar el nodo x
C. se produce underflow y se debe redistribuir el nodo x
D. todas
E. algunas
F. ninguna

## 5. se tiene un árbol B+ de orden M, suponga que se haya usado una de las claves como separador. Si la clave se borra
A. se debe borrar el separador
B. se puede borrar el separador
C. no se toca el separador
D. algunas
E. ninguna

## 6. se definen 4 índices para un archivo de datos. Dichos índices se implementan con árboles balanceados
A. la eficiencia de los 4 árboles es de orden similar, es decir, orden lineal
B. los 4 árboles tienen una eficiencia en términos matemáticos igual
C. alguno de los árboles pueden ser más eficiente que otro en términos matemáticos
D. todas
E. algunas
F. ninguna

## 7. sea un árbol B+ de orden M
A. ante una inserción se puede producir división
B. ante una inserción con overflow siempre se produce división
C. ante una inserción con overflow siempre se produce redistribución
D. todas
E. algunas
F. ninguna

## 8. un árbol B+ de orden M
A. es un árbol multicamino
B. es un árbol balanceado
C. es un árbol que en cada nodo tiende a llenarse en al menos 2/3
D. algunas
E. ninguna

## 9. un árbol binario de orden 4
A. puede desbalancearse
B. puede balancearse
C. si se emplean los algoritmos correctos puede quedar balanceado en altura
D. si está desbalanceado no puede presentar una eficiencia de búsqueda de orden logarítmica
E. todas
F. algunas
G. no corresponde

## 10. si se implementa un algoritmo que permita generar un árbol B+ ese algoritmo
A. no necesita manipular el puntero al nodo raíz
B. no necesita manipular el puntero al nodo de los elementos de datos menores
C. la estructura interna del árbol puede implementarse como B\*
D. todas
E. algunas

## 11. cuando se realiza un alta en un árbol B
A. se puede realizar en un nodo interno
B. siempre se produce overflow
C. puede llegar a necesitar realizar una fusión de nodos
D. siempre se llega hasta el nivel hoja
E. ninguna

## 12. cuáles propiedades corresponden a un árbol B+ de prefijos simples
A. cada nodo puede tener como máximo M descendientes, siendo M el orden del árbol
B. un nodo que tiene X descendientes debe tener X-1 claves
C. está siempre balanceado, sin importar los elementos que se inserten
D. todas las anteriores

## 13. la eficiencia promedio de búsqueda en un árbol B tiene
A. orden lineal
B. orden logaritmico
C. orden constante
D. ninguna

## 14. en un árbol B de orden 50, cuando quedan 25 elementos en un nodo
A. se produce underflow y necesariamente debe concatenarse con un adyacente hermano
B. se produce underflow y necesariamente debe redistribuirse con un adyacente hermano
C. se produce underflow y la operación a realizar depende del estado de los nodos adyacentes hermanos
D. no se produce underflow

## 15. un índice primario es
A. una estructura de datos adicional que contiene el mismo volumen de información que el archivo original
B. una estructura de datos adicional que permite ordenar físicamente el archivo original
C. una estructura de datos adicional que agiliza el acceso a la información del archivo
D. una estructura de datos adicional que puede contener mayor volumen de información que el archivo original
E. ninguna

## 16. un árbol binario
A. es una estructura de datos lineal, en la cual cada nodo puede tener a lo sumo dos hijos
B. es una estructura de datos no lineal que siempre se encuentra balanceada
C. es una estructura de datos no lineal donde cada nodo tiene dos hijos
D. es una estructura de datos lineal que se puede desbalancear
E. es una estructura de datos no lineal que puede llegar a tener un orden lineal de búsqueda

## 17. un índice secundario es
A. una estructura de datos adicional que permite asociar una o varias claves primarias con una clave secundaria
B. una estructura de datos adicional que contiene el mismo volumen de información que el archivo original
C. una estructura de datos original que ordena físicamente el archivo original
D. una estructura de datos adicional que permite relacionar una clave secundaria con una sola clave primaria
E. todas

## 18. cuando se realizan bajas en un árbol B
A. siempre se aplica redistribución
B. siempre se aplica fusión
C. siempre se accede a nivel hoja
D. la altura del árbol siempre se reduce
E. algunas veces puede llegar a reducir la altura del árbol
F. hay más de una respuesta correcta

## 19. en un árbol B
A. cada nodo contiene X elementos y X-1 hijos
B. en algún caso la raíz puede contener un solo hijo
C. los nodos que contienen X elementos, contienen X+1 hijos
D. los nodos hojas pueden no estar al mismo nivel
E. ninguna es correcta
F. hay más de una correcta

## 20. en un árbol B+
A. para buscar un elemento siempre se llega al nivel hoja
B. los nodos hojas no deben estar enlazados entre sí
C. los nodos internos conforman un índice para llegar a un elemento buscado
D. hay más de una correcta
E. ninguna

## 21. con respecto a la paganización de un árbol binario
A. cada página debe contener como mínimo 16 claves
B. divide el árbol binario en páginas que almacena en memoria principal
C. para que sea más eficiente es necesario que las páginas se ubiquen en direcciones cercanas
D. ninguna de las anteriores

## 22. un árbol que no está balanceado a. puede ser un árbol binario
A. puede ser un árbol binario
B. puede ser un árbol multicamino
C. puede ser un árbol binario paginado
D. no puede ser un árbol B+
E. no puede ser un árbol B\*
F. todas las anteriores
G. ninguna de las anteriores

## 23. un árbol B de orden 200
A. en una hoja, puede tener hasta 99 elementos
B. en una hoja, puede tener más de 99 elementos
C. en una hoja, puede tener menos de 99 elementos
D. la raíz siempre tiene hijos
E. la raíz tiene hijos si el árbol tiene mas de 50 elementos

## 24. un árbol B+ de prefijos simples
A. se usa para representar un índice de un archivo
B. se usa para lograr acceso secuencial rápido a un archivo
C. optimiza el espacio requerido para almacenar el árbol
D. todas las anteriores son correctas

## 25. los árboles B\*
A. permiten localizar un registro de manera más eficiente que un árbol B, porque además permiten una búsqueda secuencial eficiente
B. permiten localizar un registro de manera más eficiente que un árbol B, cuando ambos árboles tienen un solo nodo respectivamente
C. completan los nodos en al menos 2/3 de su capacidad
D. los nodos terminales no aparecen en igual nivel

## 26. dado un árbol B+
A. todos sus nodos siempre tienen claves del archivo
B. se lo puede usar solo para recorrer secuencialmente al archivo
C. es más eficiente que un árbol B en la búsqueda de un elemento
D. ninguna de las anteriores

## 27. cuáles de las siguientes definiciones pueden atribuirse a un árbol binario
A. es una estructura de datos no lineal, en la cual cada nodo puede tener a lo sumo dos hijos
B. es una estructura de datos no lineal que siempre se encuentra balanceada
C. es una estructura e datos no lineal que se encuentra balanceada en altura
D. es una estructura de datos no lineal en la cual cada nodo puede tener un número de hijos ilimitado

## 28. un árbol multicamino es
A. una estructura de datos no lineal en la cual cada nodo puede tener un número determinado de hijos
B. es una estructura de datos no lineal que siempre se encuentra balanceada
C. es una estructura de datos no lineal que se encuentra balanceada en altura
D. es una estructura de datos no lineal en la cual cada nodo puede tener a lo sumo 5 hijos

## 29. cuáles propiedades corresponden a un árbol B
A. cada nodo puede tener como máximo M descendientes siendo M el orden del arbol
B. un nodo que tiene X descendientes debe tener X-1 claves
C. está siempre balanceado, sin importar los elementos que se inserten
D. todas las propiedades anteriores corresponden a un árbol B

## 30. un árbol B\*
A. es más eficiente en el algoritmo de búsqueda que un árbol B
B. la altura puede ser inferior a la de un árbol B porque los elementos se distribuyen más eficientemente en los nodos
C. la altura puede ser superior a la de un árbol B porque los elementos se distribuyen más eficientemente en los nodos
D. permite acceder secuencialmente a los elementos del árbol

## 31. cuando se borra un elemento de un nodo en un árbol B
A. el elemento debe estar en un nodo terminal, si no lo está debe ser llevado a un nodo terminal
B. a veces puede producirse underflow en el nodo y que esto produzca a una redistribución
C. a veces puede producirse underflow en un nodo y que esto produzca una concatenación
D. todas las respuestas son correctas

## 32. si el orden de un árbol B es 100 y al borrar un elemento quedan 48 en ese nodo
A. se produce underflow y necesariamente debe concatenarse con un adyacente hermano
B. se produce underflow y necesariamente debe redistribuirse con un adyacente hermano
C. se produce underflow y la operación a realizar depende del estado de los nodos adyacentes hermanos
D. no se produce underflow

## 33. cuáles de las siguientes definiciones pueden atribuirse a un árbol binario
A. es una estructura de datos lineal en la cual cada nodo puede tener a lo sumo dos hijos
B. es una estructura de datos no lineal que siempre se encuentra balanceada
C. es una estructura de datos no lineal que se encuentra balanceada en altura
D. es una estructura de datos no lineal en la cual cada nodo puede tener un número de hijos ilimitado
E. ninguna de las anteriores

## 34. un árbol multicamino es
A. una estructura de datos lineal en la cual cada nodo puede tener un número indeterminado de hijos
B. una estructura de datos no lineal que siempre se encuentra balanceada
C. una estructura de datos no lineal que se encuentra balanceada en altura
D. ninguna de las anteriores

## 35. la eficiencia promedio de búsqueda en un archivo a partir de disponer de un archivo implementado con un árbol del tipo B (B,B+,B\*)
A. orden lineal
B. orden logaritmico
C. 1
D. no dispongo datos para contestar

## 36. si el orden de un árbol B es 100, y al borrar un elemento quedan 49 en ese nodo
A. se produce underflow y necesariamente debe concatenarse con un adyacente hermano
B. se produce underflow y necesariamente debe redistribuirse con un adyacente hermano
C. se produce underflow y la operación a realizar depende del estado de los nodos adyacentes hermanos
D. no se produce underflow

## 37. dado un árbol B+
A. todos sus nodos siempre tienen el registro completo del archivo
B. se lo puede usar solo para recorrer secuencialmente al archivo
C. puede ser más ineficiente que un árbol B en la búsqueda de un elemento
D. ninguna de las anteriores

## 38. dado un árbol B+
A. todos sus nodos siempre tienen el registro completo del archivo
B. se lo puede usar solo para recorrer secuencialmente al archivo
C. puede ser más ineficiente que un árbol B en la búsqueda de un elemento
D. ninguna de las anteriores

## 39. un árbol binario
A. tiene igual eficiencia para la búsqueda de información que un árbol B\*
B. tiene igual eficiencia para la búsqueda de información que un árbol B\* con prefijos simples
C. se desbalancean fácilmente
D. nignuna de las anteriores

## 40. un árbol B+ de prefijos simples
A. se usa para ordenar físicamente un archivo
B. se usa para lograr acceso rápido a la información de un archivo
C. se usa para lograr acceso secuencial rápido a un archivo
D. se usa para lograr acceso directo a elementos de un archivo
E. ninguna de las anterioes

## 41. cuáles propiedades corresponden a un árbol B\* de orden M?
A. la diferencia máxima de altura entre los dos subárboles cualesquiera que comparten raíz es 1
B. un nodo terminal tiene como mínimo \[M/2\]-1 claves
C. cada nodo puede tener como máximo M hijos
D. un nodo no terminal que tiene K descendientes debe tener K-1 claves
E. ninguna de las anteriores

## 42. un árbol AVL es:
A. un árbol n-ario (n \> 2\)
B. un árbol B
C. un árbol binario paginado
D. un árbol binario balanceado en altura (BA(1))
E. ninguna de las anteriores

## 43. al trabajar con un árbol B:
A. cuando sucede overflow, algunas veces se debe realizar el proceso de división del nodo
B. cuando sucede underflow, algunas veces se debe realizar el proceso de concatenación del nodo
C. cuando sucede overflow, algunas veces se debe realizar el proceso de redistribución del nodo
D. cuando sucede underflow, algunas veces se debe realizar el proceso de redistribución del nodo
E. ninguna de las anteriores

## 44. con respecto a un árbol B\*
A. es más eficiente realizar una búsqueda sobre un árbol B que sobre un árbol B\*
B. la altura puede ser inferior a la de un árbol B porque los elementos se distribuyen más eficientemente en los nodos
C. permite acceder secuencialmente a los elementos
D. ninguna de las anteriores

## 45. cuando se inserta un elemento en un árbol binario
A. siempre se debe generar un nuevo nodo
B. siempre es necesario acceder al nivel hoja
C. algunas veces puede llegar a reducir la altura del árbol
D. siempre aumenta la altura del árbol
E. nunca aumenta la altura del árbol
F. hay más de una respuesta correcta

## 46. cuando se realiza un alta en un árbol B:
A. se puede realizar en un nodo interno
B. siempre produce overflow
C. puede llegar a necesitar de realizar una fusión de nodos
D. siempre se llega hasta el nivel hoja
E. ninguna respuesta es la correcta

## 47. en un árbol B
A. cada nodo contiene X elementos y X-1 hijos
B. en algunos casos la raíz puede tener un solo hijo
C. los nodos que contienen X elementos, contienen X+1 hijos
D. los nodos hojas pueden no estar al mismo nivel
E. ninguna respuesta es la correcta
F. hay más de una opción correcta

## 48. un árbol B\*
A. distribuye las claves de manera más eficiente que un árbol B
B. la altura puede ser inferior a la de un árbol B+ porque los elementos se distribuyen más eficientemente en los nodos
C. la altura puede ser superior a la de un árbol B porque los elementos se distribuyen más eficientemente en los nodos
D. permite acceder secuencialmente a los elementos del árbol
E. hay dos respuestas anteriores correctas

## 49. cuando se borra un elemento de un nodo en un árbol b:
A. el elemento debe estar en un nodo terminal, si no lo está debe ser llevado a un nodo terminal
B. a veces puede producirse underflow en el nodo, y que esto produzca a una redistribución
C. puede borrarse un elemento que no esté necesariamente ubicado en un nodo terminal
D. alguna de las anteriores respuestas son correctas

## 50. suponga que se genera un árbol binario para implantar un índice de un archivo. El índice es por la clave unívoca legajo que ocupa 10 bytes. Entonces, cada nodo del árbol ocupará:
A. 18 bytes
B. a lo sumo 18 bytes
C. más de 21 bytes
D. 10 bytes
E. ninguna de las anteriores

## 51. cuando un arbol B tiende a llenarse
A. se debe procurar mas espacio para el archivo que lo contiene, reacomodando todos los nodos
B. se debe procurar mas espacio para el archivo que lo contiene, reacomodando el nodo padre y sus hermanos
C. se debe procurar mas espacio para el archivo
D. todas las anteriores
E. algunas de las anteriores
F. ninguna de las anteriores

## 52. cuáles de las siguientes propiedades no corresponde a un arbol b\* de orden M
A. cada nodo del arbol puede contener máximo M descendientes y M-1 elementos
B. la raíz no posee descendientes o posee \[M/2\] descendientes
C. todos los nodos terminales se encuentran al mismo nivel
D. los nodos no terminales ni raíz tienen mas de \[M/2\] y a lo sumo M descendientes
E. un nodo con x descendientes contienen x-1 elementos

## 53. un árbol que se encuentra balanceado
A. puede ser un arbol binario
B. puede ser un árbol multicamino
C. puede ser un árbol B+
D. puede ser un árbol B\*
E. todas las anteriores son correctas
F. c y de son correctas
G. b, cyd son correctas
H. by d son correctas
I. ninguna de las anteriores es correcta

## 54. la eficiencia de busqueda de un arbol B
A. es de orden lineal
B. puede ser de orden lineal, bajo alguna circunstancia del arbol generado
C. es de orden logaritmico
D. es de orden constante (orden del arbol)
E. by c son correctas
F. b, c y d son correctas
G. ninguna opción es correcta

## 55. dado un archivo con registros de longitud fija. Suponga que tiene un índice correspondiente a una clave univoca. Suponga que se crea un arbol de orden 200 para almacenar ese índice univoca. Si archivo y el arbol generado tuvieran 300 elementos insertados entonces:
A. si se creara un arbol B tendría la misma altura que crear un arbol B\*
B. si se creara un arbol B tendría mayor altura que un arbol B\*
C. si se creara un arbol B tendría menor altura que un arbol B\*
D. no tengo datos suficientes para contestar la pregunta

## 56. un árbol B+ de prefijos simples
A. a veces no tiene prefijos
B. puede no tener prefijos simples
C. si tiene prefijos simples, las hojas están enlazadas
D. si no tiene prefijos simples, las hojas están enlazadas
E. todas las anteriores
F. algunas de las anteriores
G. ninguna de las anteriores

## 57. un Arbol B+
A. al realizar un inserción, puede tener nodos hojas con underflow
B. al realizar una baja, puede tener nodos hojas con overflow
C. al realizar una inserción, puede requerirse concatenación
D. al realizarse una baja, puede requerirse división
E. al realizarse un alta puede requerirse redistribución
F. todas las anteriores
G. algunas de las anteriores
H. ninguna de las anteriores

## 58. un arbol B+ de prefijos simples de orden M
A. se puede aplicar a una clave única, cuyo atributo es un string
B. se puede aplicar a una clave secundaria, cuyo atributo es un string
C. se puede aplicar a una clave primaria, cuyo atributo es un entero
D. se puede aplicar solamente a una clave unívoca, cuyo atributo es string
E. todas las anteriores son correctas
F. a y b son las opciones correctas
G. a, cyd son las opciones correctas
H. a, b y d son las opciones correctas
I. ninguna de las opciones que tengo es correcta

## 59. un árbol binario
A. puede tener eficiencia de búsqueda logaritmica
B. puede estar balanceado si tiene 127 elementos
C. puede tener eficiencia de búsqueda lineal
D. todas las anteriores son correctas
E. algunas de las anteriores son validas
F. ninguna de las anteriores son validas

## 60. cuáles de las siguientes propiedades no corresponde a un arbol B\* de orden M
A. cada nodo del arbol puede contener máximo M descendientes y M-1 elementos
B. la raíz no posee descendientes o posee \[M/2\] descendientes
C. todos los nodos terminales se encuentran al mismo nivel
D. los nodos no terminales ni raíz tienen mas de \[M/2\] y a lo sumo M descendientes
E. un nodo con X descendientes contienen X-1 elementos

## 61. dado un arbol B\* de orden 100
A. el nodo raíz pude tener solamente 3 hijos en algún momento de su construcción
B. un nodo terminal puede producir un underflow, si al borrar un elemento quedan 48 en el nodo
C. puede ser que un nodo terminal con 50 elementos, tenga 51 hijos
D. todas las respuestas anteriores son correctas
E. las opciones a y b son correctas
F. las opciones b y c son correctas
G. las opciones a y c son correctas
H. ninguna opción anterior es correcta

## 62. una inserción en un nodo cualquiera (terminal) de arbol B
A. puede generar overflow
B. puede generar división de un solo nodo
C. pueden dividirse tres nodos
D. todas las anteriores son correctas
E. las dos primeras son correctas
F. la segunda y tercera son correctas
G. la primera y la tercera son correctas

## 63. un arbol B
A. puede ser un arbol AVL
B. puede guardarse en memoria RAM
C. puede implementar una clave no univoca
D. puede tener acceso secuencial eficiente y rápido
E. todas las anteriores son correctas
F. algunas de las anteriores son correctas
G. ninguna de las anteriores son correctas

## 64. cuáles de las siguientes propiedades NO corresponde a un arbol b+ de orden M
A. cada nodo del arbol puede contener como máximo M descendientes y M-1 elementos
B. la raíz no posee descendientes o tiene al menos dos
C. un nodo con x descendientes tiene X-1 elementos
D. los nodos terminales tiene como máximo M-1 elementos
E. los nodos no terminales pueden contener como mínimo \[ 2M/3 \] descendientes
F. los nodos no terminales puede contener como mínimo \[M/2\] descendientes
G. todas las respuestas anteriores corresponden a propiedades de arboles B+

## 65. cuando un arbol B+ de prefijos simples tiende a llenarse
A. se debe procurar mas espacio para el archivo que lo contiene, reacomodando todos los nodos
B. se debe procurar mas espacio para el archivo que lo contiene, reacomodando el nodo padre y sus hermanos
C. se debe procurar mas espacio para el archivo
D. todas las anteriores
E. algunas de las anteriores
F. ninguna de las anteriores

## 66. un árbol B+
A. siempre tiene más claves que un árbol B, para el mismo archivo de datos
B. siempre tiene más claves que un árbol B\*, para el mismo archivo de datos
C. siempre es más alto que un árbol B
D. siempre es más alto que un árbol B\*
E. todas de las anteriores
F. algunas de las anteriores
G. ninguna de las anteriores

## 67. cuando se inserta un elemento en un árbol binario
A. siempre se crea un nuevo nodo
B. siempre es necesario acceder al nivel hoja
C. puede siempre insertarse a derecha del padre
D. puede aumentar la altura del árbol
E. todas las anteriores son validas
F. algunas de las anteriores son validas
G. ninguna de las anteriores son validas

## 68. un arbol balanceado de orden 200
A. se desbalancea cuando la raíz es el único nodo del arbol y esta produce overflow en una inserción
B. puede contener un nodo con 99 hijos y 99 claves
C. dos nodos adyacentes hermanos, de diferente padre, pueden estar completos, es decir con 199 elementos
D. todos los nodos terminales están a la misma distancia de todos los nodos raíz
E. todas las anteriores son correctas
F. algunas de las anteriores son correctas
G. ninguna de las anteriores son correctas

## 69. un arbol b de orden 130
A. puede tener la raíz con solamente dos hijos
B. tienen todos los nodos terminales en igual nivel
C. puede tener todos sus nodos ocupados en al menos 2/3 de su capacidad
D. todas las anteriores son correctas
E. las opciones a y b son correctas
F. las opciones b y c son correctas
G. las opciones a y c son correctas
H. ninguna opción es correcta

## 70. suponga que sobre un nodo de un árbol B\* se produce overflow. En dicho caso se puede
A. aplicar saturación progresiva encadenada
B. aplicar doble dispersión
C. aplicar un área de desborde separada para el nodo
D. redistribución
E. división
F. todas las anteriores
G. algunas de las anteriores
H. ninguna de las anteriores

## 71. un árbol que se encuentra balanceado
A. puede ser un arbol binario
B. puede ser un árbol multicamino
C. puede ser un árbol B+
D. puede ser un árbol B\*
E. todas las anteriores son correctas
F. c y de son correctas
G. b, cy d son correctas
H. by d son correctas
I. ninguna de las anteriores es correcta

## 72. sea un problema donde un índice correspondiente a una clave unívoca se implementa como un arbol balanceado
A. el archivo de datos debe ser de registros de longitud fija
B. el archivo de datos puede ser de registros de longitud variable
C. el archivo de datos no puede admitir bajas con recuperación de espacio
D. las opciones a y b son correctas
E. las opciones a y c son correctas
F. las opciones b y c son correctas
G. ninguna opción es correcta

## 73. un Arbol B+
A. siempre tiene más claves que un árbol B, para el mismo archivo de datos
B. siempre tiene más claves que un árbol B\*, para el mismo archivo de datos
C. siempre es mas alto que un árbol B
D. siempre es más alto que un árbol B\*
E. todas de las anteriores
F. algunas de las anteriores
G. ninguna de las anteriores

## 74. suponga que el nodo terminal de un arbol B+ de prefijos simples de orden 7 tiene las claves GONZALEZ, GOÑEZ, GOODMAN, GOPLANI, GORBA y en dicho nodo se inserta una clave nueva GUTIERREZ, entonces:
A. se produce overflow, y luego de dividir, al padre del nodo se sube la clave GOP
B. se produce overflow, y luego de dividir, al padre del nodo se sube la clave GOO
C. se produce overflow, y luego de dividir se sube la clave GO
D. todas las anteriores pueden ser correctas, depende el algoritmo utilizado
E. ay b pueden se correctas, dependen del algoritmo utilizado
F. ay c pueden ser correctas, dependen del algoritmo utilizado
G. by cpueden ser correctas, dependen del algoritmo utilizado
H. ninguna de las anteriores es correcta

## 75. la eficiencia de búsqueda de una clave en un arbol B+ es
A. de orden lineal
B. de orden logaritmico similar a un arbol B
C. de orden logaritmico, similar a un arbol B\*
D. de orden fijo, dado que los elementos de los nodos terminales están linkeados juntos
E. las respuestas a, b y c son correctas
F. las respuestas b, c y d son correctas
G. las respuestas b y c son correctas
H. ninguna de las respuestas anteriores es correcta

## 76. un árbol AVL
A. es binario
B. está balanceado
C. no puede estar completamente balanceado
D. si es binario, está balanceado
E. si no es binario, puede no estar balanceado completamente
F. algunas de las anteriores
G. ninguna

## 77. sea un archivo de alumnos que manera registros de longitud fija y que usa la técnica de primer ajuste para recuperar espacio en el caso de borrado. Si se implementa un índice por clave unívoca legajo
A. se puede generar un árbol B para implantar ese índice
B. se puede generar un árbol B\* para implantar ese índice
C. se puede generar un árbol B+ para implantar ese índice
D. se puede implantar un 'árbol B+ de prefijos simples para implantar ese índice
E. todas son correctas
F. algunas
G. ninguna
H. la pregunta es inconsistente, no hay correcta

## 78. dado un archivo con registros de longitud fija. Suponga que tiene un índice correspondiente a una clave unívoca. Suponga que se crea un árbol de orden 200 para almacenar ese índice univoco. Si el archivo y el árbol generado tuvieran 300 elementos insertados entonces
A. si se crea un árbol B tendría la misma altura que crear un árbol B\*
B. si se crea un árbol B tendría mayor altura que un árbol B\*
C. si se crea un árbol B tendría menor altura que un árbol B\*
D. no tengo suficientes datos

## 79. dado un árbol B. Suponga que se tienen tres nodos terminales A, B y C. A adyacente hermano izquierda de B, C adyacente
A. debe redistribuir con el nodo C si la política es derecha o izquierda
B. Suponga que se tienen tres nodos terminales A, B y debe dividirse con el nodo A si la política que se usa es la de izquierda
C. A adyacente hermano izquierda de B, C adyacente hermano derecha de B. Suponga que el nodo A está completo y que el nodo C tiene lugar disponible. Se inserta un elemento en el nodo B debe redistribuir con el nodo C si la política que se usa es la derecha
D. todas las anteriores
E. algunas
F. ninguna

## 80. sea un problema donde un índice correspondiente a una clave unívoca se implementa como un árbol B\*
A. el archivo de datos debe ser de registros de longitud fija
B. el archivo de datos debe ser de registros de longitud variable
C. el archivo de datos puede admitir bajas con recuperación de espacio
D. las opciones a y b son correctas
E. las opciones a y c son correctas
F. by c son correctas
G. ninguna es correcta

## 81. cuando un árbol tiende a llenarse
A. se debe procurar más espacio para el archivo que lo contiene, reacomodando todos los nodos
B. se debe procurar más espacio para el archivo que lo contiene, reacomodando el nodo padre y sus hermanos
C. se debe procurar más espacio para el archivo
D. todas
E. algunas
F. ninguna

## 82. un árbol B+
A. siempre tiene más claves que un árbol B para el mismo archivo de datos
B. siempre tiene más claves que un árbol B\* para el mismo archivo de datos
C. siempre es más alto que un árbol B
D. siempre es más alto que un árbol B\*
E. todas las anteriores
F. algunas de las anteriores
G. ninguna

## 83. un árbol B+
A. puede ser de prefijos simples
B. si es de prefijos simples, está ordenado
C. si no es de prefijos simples, está ordenado
D. está siempre ordenado
E. todas las anteriores
F. algunas

## 84. en árboles B, la política izquierda o derecha, determina:
A. se intenta redistribuir con el hermano adyacente izquierdo, si no es posible, se intenta con el hermano adyacente derecho si tampoco es posible se fusiona con el hermano adyacente izquierdo
B. se intenta redistribuir con el hermano adyacente derecho si no es posible, se intenta con el hermano adyacente izquierdo, si tampoco es posible, se fusiona con hermano adyacente derecho
C. se intenta fusionar con el hermano adyacente derecho, si no es posible, se intenta con el hermano adyacente izquierdo, si tampoco es posible, se redistribuye con hermano adyacente derecho
D. se intenta fusionar con el hermano adyacente izquierdo, si no es posible, se intenta con el hermano adyacente derecho, si tampoco es posible, se redistribuye con hermano adyacente izquierdo

## 85. un árbol binario
A. puede tener eficiencia de búsqueda logaritmica
B. puede estar balanceado si tiene 127 elementos
C. puede tener eficiencia de búsqueda lineal
D. todas las anteriores son correctas
E. algunas de las anteriores son validas
F. ninguna de las anteriores son validas

## 86. cuáles de las siguientes propiedades no corresponde a un arbol B\* de orden M
A. cada nodo del arbol puede contener máximo M descendientes y M-1 elementos
B. la raíz no posee descendientes o posee \[M/2\] descendientes
C. todos los nodos terminales se encuentran al mismo nivel
D. los nodos no terminales ni raíz tienen mas de \[M/2\] y a lo sumo M descendientes
E. un nodo con x descendientes contienen x-1 elementos

## 87. dado un arbol B\* de orden 100
A. el nodo raíz pude tener solamente 3 hijos en algún momento de su construcción
B. un nodo terminal puede producir un underflow, si al borrar un elemento quedan 48 en el nodo
C. puede ser que un nodo terminal con 50 elementos, tenga 51 hijos
D. todas las respuestas anteriores son correctas
E. las opciones a y b son correctas
F. las opciones b y c son correctas
G. las opciones a y c son correctas
H. ninguna opción anterior es correcta

## 88. una inserción en un nodo cualquiera (terminal) de arbol B
A. puede generar overflow
B. puede generar división de un solo nodo
C. pueden dividirse tres nodos
D. todas las anteriores son correctas
E. las dos primeras son correctas
F. la segunda y tercera son correctas
G. la primera y la tercera son correctas

## 89. dado un arbol B de prefijos simples de orden 100
A. un nodo entra en underflow si se borra un elemento y solo quedan 48
B. un nodo no terminal ni raíz tendrá al menos \[M/2\] hijos
C. puede ser que la raíz tenga solamente dos hijos en algun momento
D. todas las anteriores son correctas
E. algunas de las anteriores son correcta
F. ninguna de las anteriores son correctas

## 90. un arbol B
A. puede ser un arbol AVL
B. puede guardarse en memoria RAM
C. puede implementar una clave no univoca
D. puede tener acceso secuencial eficiente y rápido
E. todas las anteriores son correctas
F. algunas de las anteriores son correctas
G. ninguna de las anteriores son correctas

## 91. cuáles de las siguientes propiedades NO corresponde a un arbol B+ de orden M
A. cada nodo del arbol puede contener como máximo M descendientes y M-1 elementos
B. la raíz no posee descendientes o tiene al menos dos
C. un nodo con x descendientes tiene x-1 elementos
D. los nodos terminales tiene como máximo M-1 elementos
E. los nodos no terminales pueden contener como mínimo \[ 2M/3 \] descendientes
F. los nodos no terminales puede contener como mínimo \[M/2\] descendientes
G. todas las respuestas anteriores corresponden a propiedades de arboles B+

## 92. cuando un arbol B+ de prefijos simples tiende a llenarse
A. se debe procurar mas espacio para el archivo que lo contiene, reacomodando todos los nodos
B. se debe procurar mas espacio para el archivo que lo contiene, reacomodando el nodo padre y sus hermanos
C. se debe procurar mas espacio para el archivo
D. todas las anteriores
E. algunas de las anteriores
F. ninguna de las anteriores

## 93. un árbol B+
A. siempre tiene más claves que un árbol B, para el mismo archivo de datos
B. siempre tiene más claves que un árbol B\*, para el mismo archivo de datos
C. siempre es mas alto que un árbol B
D. siempre es más alto que un árbol B\*
E. todas de las anteriores
F. algunas de las anteriores
G. ninguna de las anteriores

## 94. cuando un arbol B tiende a llenarse
A. se debe procurar mas espacio para el archivo que lo contiene, reacomodando todos los nodos
B. se debe procurar mas espacio para el archivo que lo contiene, reacomodando el nodo padre y sus hermanos se debe procurar mas espacio para el archivo
D. todas las anteriores
E. algunas de las anteriores
F. ninguna de las anteriores

## 95. cuáles de las siguientes propiedades no corresponde a un arbol B\* de orden M
A. cada nodo del arbol puede contener máximo M descendientes y M-1 elementos
B. la raíz no posee descendientes o posee \[M/2\] descendientes
C. todos los nodos terminales se encuentran al mismo nivel
D. los nodos no terminales ni raíz tienen mas de \[M/2\] y a lo sumo M descendientes
E. un nodo con x descendientes contienen x-1 elementos

## 96. un árbol que se encuentra balanceado
A. puede ser un arbol binario
B. puede ser un árbol multicamino
C. puede ser un árbol B+
D. puede ser un árbol B\*
E. todas las anteriores son correctas
F. c y de son correctas
G. b, cy d son correctas
H. by d son correctas
I. ninguna de las anteriores es correcta

