# Preguntas promoción- hashing

## 1. una colisión
A. siempre genera saturación
B. requiere usar saturación progresiva
C. puede producir saturación
D. más de una es correcta
E. ninguna es correcta

## 2. La DE:
A. es un parámetro de eficiencia en cualquier tipo de hashing
B. es un parámetro de eficiencia sólo para un tipo de hashing
C. permite detectar si la cantidad de espacio libre en el archivo puede crecer
D. permite detectar si la cantidad de elementos del archivo puede crecer
E. algunas
F. ninguna

## 3. una colisión
A. puede no ocurrir si hay al menos dos claves sinónimos para una función de hashing
B. puede ocurrir si hay al menos dos claves sinónimos para una función de hashing
C. puede utilizar un algoritmo para tratamiento de registros en saturación
D. puede no utilizar un algoritmo para tratamiento de registros en saturación
E. todas
F. algunas
G. ninguna

## 4. cuáles de los siguientes parámetros afecta la eficiencia de la dispersión
A. cantidad de elementos del archivo
B. cantidad de espacio para almacenar el archivo
C. densidad de empaquetamiento
D. función de dispersión
E. algoritmos para el tratamiento de registros en saturación
F. todas
G. algunas
H. ninguna

## 5. si se quiere dispersar un archivo de 40.000 elementos
A. se requiere un archivo de 40.000 cubetas
B. se requiere un archivo de al menos 40.000 cubetas
C. se requiere un archivo de menos de 40.000 cubetas
D. todas
E. algunas
F. ninguna

## 6. si se dispone la DE de un archivo
A. siempre se puede calcular la cantidad probable de registros en saturación
B. no se puede calcular la cantidad probable de registros en saturación
C. si se calcula la cantidad probable de registros en saturación, la DE fue mayor que 1
D. si se calcula la cantidad probable de registros en saturación, la DE fue menor que 1
E. algunas
F. ninguna

## 7. a partir de un archivo dispersado con hashing extensible:
A. siempre es posible agregar elementos al archivo
B. algunas veces es posible agregar elementos al archivo
C. se puede utilizar dispersión doble para tratar registros en saturación
D. no se puede utilizar saturación progresiva para tratar registros en saturación
E. algunas
F. ninguna

## 8. si se desea ordenar físicamente un archivo:
A. se puede usar hashing extensible
B. se puede utilizar dispersión doble para tratar registros en saturación
C. se puede utilizar saturación progresiva para tratar registros en saturación
D. se puede utilizar saturación progresiva encadenada para tratar registros en saturación
E. la DE debe ser menor o igual a 1
F. todas
G. algunas
H. ninguna

## 9. el método de tratamiento de desbordes:
A. afecta la DE
B. puede afectar la DE
C. afecta la DE en casos especiales
D. afecta la DE en la mayoría de los casos
E. todas
F. algunas
G. ninguna

## 10. una función de hash perfecta
A. es difícil de conseguir
B. necesita de un algoritmo para tratamiento de registros en saturación
C. puede tener menos del 1% de claves sinónimos
D. no tiene claves sinónimas
E. todas
F. algunas

## 11. si ocurrió saturación
A. hubo colisión
B. no hubo colisión
C. pudo haber ocurrido colisión
D. hay más de 2 claves sinónimo
E. todas
F. algunas
G. ninguna

## 12. una colisión se produce
A. cuando dos registros diferentes obtienen de la función de hash la misma dirección de disco
B. cuando dos registros iguales obtienen de la función de hash direcciones diferentes de disco
C. cuando un registro no cabe en el lugar donde debe almacenarse de acuerdo al resultado de la función de hash
D. cuando dos registros diferentes obtienen de la función de hash direcciones diferentes de disco

## 13. la eficiencia promedio de búsqueda en un archivo a partir de estar organizado mediante política de hashing:
A. orden lineal
B. orden logarítmico
C. orden constante
D. no dispongo de datos para contestar la pregunta

## 14. la eficiencia de búsqueda de un registro en un archivo organizado mediante hashing estático tiene:
A. orden lineal
B. algunas veces es uno
C. siempre es uno
D. orden logaritmico

## 15. la técnica de saturación progresiva encadenada:
A. evita la generación de colisiones
B. necesita que cada cubeta tenga capacidad para dos o más registros
C. requiere al menos de dos funciones de hash para el tratamiento de los desbordes
D. ninguna de las anteriores

## 16. la densidad de empaquetamiento se puede definir como:
A. DE \= cantidad de registros / (cantidad de cubetas \* capacidad de cubeta)
B. la proporción de espacio asignado al archivo que en realidad almacena registros
C. la relación entre la cantidad de registros y la cantidad de cubetas del archivo
D. ninguna de las anteriores
E. todas las anteriores

## 17. la densidad de empaquetamiento en un archivo con registros con longitud variable:
A. se calcula como el cociente entre la cantidad de registros del archivo y la cantidad de espacio disponible
B. es útil para establecer la proporción de espacio del archivo asignado que en realidad almacena registros
C. a medida que disminuye, aumenta la probabilidad de overflow
D. a medida que disminuye, hay más desperdicio de espacio
E. alguna de las anteriores
F. ninguna de las anteriores

## 18. cuál de las siguientes definiciones corresponden al método de hash:
A. técnica para generar una dirección base única para una clave dada
B. técnica que convierte la clave asociada a un registro de datos en un número aleatorio, que se utiliza para determinar donde se almacena el registro
C. técnica de almacenamiento y recuperación que usa una función para mapear registros en direcciones de almacenamiento en memoria secundaria
D. todas las anteriores son aplicables

## 19. la técnica de hash
A. entorpece la inserción y el borrado de elementos capacidad de almacenamiento de cada sector del archivo
B. la localización de un registro siempre debe utilizar una tabla adicional en memoria densidad de empaquetamiento
C. no es conveniente de aplicar sobre claves secundarias método de tratamiento de desbordes
D. requiere al menos de dos funciones de hash para el tratamiento de los desbordes 20\) cuál de los siguientes conceptos corresponden con parámetros de la dispersión todos los anteriores

## 21. la densidad de empaquetamiento se define como
A. el cociente entre cantidad de registros y espacio disponible en el archivo
B. el cociente entre la cantidad de registros y la cantidad de nodos del archivo
C. el cociente entre la cantidad de registros, y el producto entre la cantidad de nodos y el contenido posible de registros de cada nodo
D. hay más de una respuesta correcta

## 22. cuando la densidad de empaquetamiento de un archivo tiende a uno
A. es necesario redefinir el espacio disponible únicamente
B. el archivo se completa y no es posible incorporar más elementos
C. se debe cambiar la política de hash de estática a dinámica
D. es necesario redefinir el espacio disponible y rehashear todo el archivo

## 23. la técnica de hash extensible:
A. presenta una variante de hash que permite no solo ubicar rápidamente los registros, sino que además permite el acceso secuencial a los mismos
B. siempre inserta un registro con un y solo un acceso a disco
C. siempre se recupera un registro con un y solo un acceso a disco
D. en algunos casos recupera un registro con un y solo un acceso a disco

## 24. cuáles de estas técnicas se pueden utilizar con un archivo de registros de longitud fija?
A. dispersión doble
B. hashing asistido por tabla
C. hashing extensible
D. ninguna de las anteriores

## 25. en un ambiente de dispersión, cuanto más grande es el tamaño de la cubeta:
A. hay más fragmentación
B. hay mayor probabilidad de saturación
C. la búsqueda dentro de la cubeta es más lenta
D. ninguna de las anteriores

## 26. la densidad de empaquetamiento se puede definir como:
A. la relación entre la cantidad de registros y la cantidad de cubetas del archivo
B. la proporción de espacio asignado al archivo que en realidad almacena registros
C. DE cantidad de registros /(cantidad de cubetas)
D. ninguna de las anteriores

## 27. se produce saturación:
A. siempre que dos registros diferentes obtienen de la función de hash la misma dirección de disco
B. siempre que dos registros iguales obtienen de la función de hash direcciones diferentes de disco
C. cuando un registro no cabe en el lugar donde debe almacenarse según el resultado de la función de hash
D. cuando dos registros diferentes obtienen de la función de hash direcciones diferentes de disco
E. ninguna de las anteriores

## 28. al utilizar la técnica de dispersión doble:
A. dada una clave, siempre se debe aplicar dos funciones: inicialmente se aplica la 1ra función, y al resultado se le aplica la 2da función para obtener finalmente la dirección de almacenamiento
B. se cuenta con dos funciones, pero sólo se aplica la 2da función si se produjo una saturación al aplicar la 1ra función
C. cuando se usa la 2da función, el valor obtenido reemplaza al anteriormente obtenido por la 1ra función
D. ninguna de las anteriores

## 29. en un ambiente de dispersión con espacio de direccionamiento estático:
A. siempre se encuentra un registro con un solo acceso a disco
B. no se permiten claves duplicadas
C. es posible usar archivos con registros de longitud variable
D. ninguna de las anteriores

## 30. con respecto a la dispersión extensible:
A. el espacio aumenta o disminuye dependiendo de los registros que contiene el archivo
B. necesita una tabla auxiliar
C. la densidad de empaquetamiento siempre se mantiene por debajo del 75%
D. ninguna de las anteriores

## 31. al usar dispersión con espacio de direccionamiento estático. ¿Cuáles de los siguientes procesos se debe realizar si se agota el espacio disponible asignado al archivo?
A. iniciar un nuevo archivo y relacionarlo con el archivo que quedó completo
B. obtener más espacio para el mismo archivo, actualizar la función de hash, y redispersar el archivo completo
C. obtener más espacio para el mismo archivo, actualizar la función de hash pero no redispersar (se usa la nueva función sólo para los nuevos elementos)
D. no es posible que se agote el espacio disponible asignado al archivo
E. ninguna de las anteriores

## 32. en un ambiente de dispersión con espacio de almacenamiento estático:
A. se debe usar archivos con registro de long fija
B. siempre se encuentra un registro con un solo acceso a disco
C. no existe orden físico de datos
D. ninguna de las anteriores

## 33. el método de tratamiento de desborde en área separada
A. utiliza una segunda función de hash para determinar donde va el registro en overflow
B. utiliza una segunda función de hash para determinar el nuevo nodo donde se guardará el registro en overflow
C. selecciona el primer nodo libre más cercano al nodo saturado
D. selecciona el primer nodo libre más cercano al saturado y los linkea
E. ninguna de las anteriores

## 34. indique cuál método de tratamiento de desborde potencialmente podría generar desplazamientos de disco (y consecuentemente demorar más tiempo) para encontrar un registro en saturación. Para este análisis debe suponer que el registro en saturación se aloja en la primera dirección disponible de acuerdo a la política de cada método:
A. saturación progresiva
B. saturación progresiva encadenada
C. doble dispersión
D. área de desborde separada

## 35. el hash con espacio de direccionamiento dinámico
A. utiliza una función de hash diferente cada vez que el tamaño del archivo crece
B. aumenta la capacidad del nodo cuando se puede producir un overflow
C. aumenta la cantidad de nodos en caso de overflow
D. todas la anteriores
E. ninguna de las anteriores

## 36. implementar hash para ordenar un archivo:
A. mejora el acceso a un archivo
B. puede empeorar el acceso a los datos de un archivo
C. si es hash extensible la mejora es notable
D. el concepto no es aplicable

## 37. el método de saturación progresiva encadenada:
A. es más eficiente que doble dispersión porque utiliza una sola función de hash
B. se demora siempre menos en la búsqueda que utilizando el método de área separado
C. es un método más de tratamiento de colisiones
D. siempre es más eficiente que cualquier situación similar resultante con el método de saturación progresiva

## 38. una función de hash
A. siempre devuelve una dirección donde se debería almacenar el registro dispersado
B. siempre devuelve una secuencia de bits que sirve para determinar dónde se debería almacenar el registro dispersado
C. siempre debe ser aleatoria
D. todas las anteriores
E. algunas de las anteriores

## 39. cuáles de los siguientes ítems puede considerarse atributos o propiedades de la técnica de hash
A. no requerir espacio adicional de almacenamiento
B. facilitar inserción y eliminación rápida de elementos en el archivo
C. permitir la búsqueda más eficiente de información en un archivo de datos
D. permitir acceso secuencial a los datos
E. todas las anteriores
F. algunas de las anteriores

## 40. cuál de los siguientes parámetros de la técnica de hash es más importante?
A. función de hash
B. tamaño de cada nodo de almacenamiento
C. densidad de empaquetamiento
D. método de tratamiento de overflow
E. ninguno es importante
F. ninguno prevalece sobre el otro

## 41. se define la densidad de empaquetamiento como
A. el cociente entre la cantidad de registros del archivo y el espacio disponible para su almacenamiento
B. el cociente entre la capacidad del archivo y los registros del archivo
C. el cociente entre la cantidad de registros del archivo, y el producto entre la cantidad de nodos disponibles y la capacidad de estos nodos c son correctas
D. las respuestas a, b Y
E. las respuestas a y b son correctas
F. las respuestas a y c son correctas
G. las respuestas b y c son correctas

## 42. la técnica de dispersión de archivos se utiliza para:
A. mantener el archivo físicamente ordenado
B. mejorar la performance de las inserciones
C. mejorar la performance de las bajas
D. no realizar grandes desplazamientos en disco
E. hay más de una respuesta correcta
F. ninguna de las opciones es correcta

## 43. cuáles de los siguientes parámetros no corresponde a hashing
A. función de hash
B. tamaño del nodo (capacidad para almacenar registros)
C. densidad de busqueda
D. forma de tratar los desbordes
E. todas las anteriores corresponden

## 44. cuál de los siguientes parámetros afecta la eficiencia de la dispersión
A. cantidad de elementos del archivo
B. cantidad de espacio para almacenar el archivo
C. densidad de empaquetamiento
D. función de dispersión
E. algoritmos para el tratamiento de registros sinónimos
F. todas las anteriores
G. algunas de las anteriores
H. ninguna de las anteriores

## 45. un archivo tratado con hash estático, que tiene una densidad de empaquetamiento del 10%
A. tiene mucha fragmentación interna
B. tiene mucha fragmentación externa
C. presenta un nivel de colisiones bajo
D. presenta un nivel de overflow bajo
E. todas las anteriores son correctas
F. las opciones b y c son correctas
G. las opciones a y c son correctas
H. las opciones a, c y d son correctas
I. las opciones b, c y d son correctas
J. ninguna opción es correcta

## 46. la función de hashing
A. afecta a la densidad de empaquetamiento
B. puede afectar a la densidad de empaquetamiento
C. afecta la densidad de empaquetamiento sólo en casos especiales
D. afecta la densidad de empaquetamiento en la mayoría de los casos
E. todas las anteriores
F. algunas de las anteriores
G. ninguna de las anteriores

## 47. la técnica de área de desborde por separado
A. utiliza un área de memoria separada para las claves en overflow
B. reduce la densidad de empaquetamiento
C. utiliza una segunda función de dispersión siempre que se desee almacenar un registro en un archivo
D. solo se aplica a la dispersión extensible
E. ayuda a predecir la cantidad de claves en overflow
F. hay más de una opción correcta
G. ninguna de las opciones anteriores es correcta

## 48. el método de área de desborde separada
A. reubica los registros en overflow
B. utiliza una segunda función de hash en caso de ser necesaria
C. puede generar áreas de overflow dentro del archivo
D. todas las anteriores son validas
E. algunas de las anteriores
F. ninguna de las anteriores

## 49. si se tiene una política de hash con espacio de direccionamiento dinámico
A. la densidad de empaquetamiento puede ser mayor que 1
B. cuando la densidad de empaquetamiento supera el 75% se debe reacomodar al archivo
C. cuando la densidad de empaquetamiento supera el 75% se debe utilizar mas espacio para nodos
D. cuando la densidad de empaquetamiento supera el 75% debe activarse una política de tratamiento de overflow, como por ejemplo área de desborde separado
E. algunas de las anteriores son validas
F. ninguna de las anteriores son validas

## 50. a partir de un archivo dispersado con hashing extensible
A. siempre es posible agregar elementos al archivo
B. algunas veces no es posible agregar elementos al archivo
C. se puede utilizar saturación progresiva encadenada para tratar registros en saturación
D. no se puede utilizar Dispersión Doble para tratar registros en saturación
E. algunas de las anteriores
F. ninguna de las anteriores

## 51. la técnica de hashing extensible
A. no utiliza una función de hash porque debe cambiar dinámicamente
B. no utiliza una función de hash porque encuentra los registros siempre en un acceso
C. utiliza una función de hash pero esta función no devuelve la dirección donde guardar el registro
D. utiliza área de desborde por separado para los registros en overflow
E. todas las anteriores son validas
F. las respuestas a y c son correctas
G. las respuestas b y c son correctas
H. las respuestas a, c y d son correctas
I. ninguna es correcta

## 52. cuál de las siguientes consignas no define hash dinámico
A. recupera los registros en un acceso a disco
B. no puede haber estructuras adicionales
C. se organiza todo el archivo de datos
D. solo puede organizarse por un UNICO criterio, la clave primaria
E. todas las anteriores pertenecen a hash dinámico

## 53. el hash con espacio de direccionamiento estático
A. puede tener densidad de empaquetamiento menor que uno
B. puede tener un tratamiento de desbordes
C. puede tener una función aleatoria y uniforme
D. todas de las anteriores
E. las opciones a y b son correctas
F. las opciones a y c son correctas
G. las opciones b y c son correctas
H. ninguna de las anteriores son correcta

## 54. si la densidad de empaquetamiento tiene a 1 ( o el 100%)
A. es conveniente utilizar dispersión doble para el tratamiento de overflow
B. se debe cambiar la función de dispersión
C. debe aumentarse el tamaño del archivo
D. debe aumentarse el tamaño de los nodos
E. todas las anteriores son validas
F. las opciones b y c son correctas
G. las opciones by d son correctas
H. las opciones c y d son correctas
I. las opciones b, c y d son correctas
J. ninguna de las opciones anteriores es correcta

## 55. cuál de los siguientes parámetros afecta la eficiencia de la dispersión
A. cantidad de elementos del archivo
B. cantidad de espacio para almacenar el archivo
C. densidad de empaquetamiento
D. función de dispersión
E. algoritmos para el tratamiento de registros en saturación
F. todas las anteriores
G. algunas de las anteriores
H. ninguna de las anteriores

## 56. cuál de los siguientes métodos sirve para el tratamiento de colisiones en hash estático
A. área de desborde por separado
B. saturación progresiva
C. saturación progresiva encadenada
D. doble dispersión
E. todas las anteriores
F. ninguna de las anteriores son validas

## 57. el método de área de desborde por separado
A. utiliza una segunda función de hash para ubicar los registros en saturación de un archivo
B. direcciona el overflow de un nodo a otro nodo diferente
C. evita generar zonas contiguas de nodos en overflow
D. todas las anteriores son validas
E. las opciones a y b son verdaderas
F. las opciones a y c son verdaderas
G. las opciones b y c son verdaderas
H. ninguna de las anteriores

## 58. la técnica de hashing extensible
A. no utiliza una función de hash porque debe cambiar dinámicamente
B. no utiliza una función de hash porque encuentra los registros siempre en un acceso
C. utiliza una función de hash pero esta función no devuelve la dirección donde guardar el registro
D. utiliza área de desborde por separado para los registros en overflow
E. todas las anteriores son validas
F. las respuestas a y c son correctas
G. las respuestas b y c son correctas
H. las respuestas a, c y d son correctas
I. ninguna es correcta

## 59. la eficiencia de búsqueda de un registro en un archivo organizado mediante dispersión estática
A. es de orden lineal
B. tiende a uno
C. siempre es uno
D. es de orden logaritmico
E. algunas de las anteriores son correctas
F. ninguno de las opciones anteriores es correcta

## 60. a partir de un archivo dispersado con hashing extensible
A. siempre es posible agregar elementos al archivo
B. algunas veces no es posible agregar elementos al archivo
C. se puede utilizar saturación progresiva encadenada para tratar registros en saturación
D. no se puede utilizar dispersión doble para tratar registros en saturación
E. algunas de las anteriores
F. ninguna de las anteriores

## 61. cuál de las siguientes consignas no define hash dinámico
A. recupera los registros en un acceso a disco
B. no puede haber estructuras adicionales
C. se organiza todo el archivo de datos
D. solo puede organizarse por un único criterio, la clave primaria
E. todas las anteriores pertenecen a hash dinámico

## 62. el hash con espacio de direccionamiento estático
A. puede tener densidad de empaquetamiento menor que uno
B. puede tener un tratamiento de desbordes
C. puede tener una función aleatoria y uniforme
D. todas de las anteriores
E. las opciones a y b son correctas
F. las opciones a y c son correctas
G. las opciones b y c son correctas
H. ninguna de las anteriores son correctas

## 63. el método de doble dispersión, para el tratamiento de colisiones
A. utiliza una segunda función de hash para ubicar a todos los registros del archivo
B. utiliza una segunda función de hash para ubicar algunos registros del archivo
C. evita generar zonas contiguas de nodos en overflow
D. todas las anteriores son validas
E. las opciones a y b son verdaderas
F. las opciones a y c son verdaderas
G. las opciones b y c son verdaderas
H. ninguna de las anteriores

## 64. el método de dispersión doble
A. afecta a la densidad de empaquetamiento
B. puede afectar a la densidad de empaquetamiento
C. afecta la densidad de empaquetamiento sólo en casos especiales
D. afecta la densidad de empaquetamiento en la mayoría de los casos
E. todas las anteriores
F. algunas de las anteriores
G. ninguna de las anteriores

## 65. con 10000 direcciones con capacidad para 4 registros cada una y 30000 claves para dispersar, entonces
A. la densidad de empaquetamiento es mayor que uno
B. la densidad de empaquetamiento es superior o igual al 75%
C. la densidad de empaquetamiento es inferior al 75% pero mayor o igual al 50%
D. la densidad de empaquetamiento es inferior al 50% pero mayor o igual al 25%
E. no se puede calcular

## 66. el método de área de desborde separada
A. reubica los registros en overflow
B. utiliza una segunda función de hash en caso de ser necesaria
C. puede generar áreas de overflow dentro del archivo
D. todas las anteriores son validas
E. algunas de las anteriores
F. ninguna de las anteriores

## 67. el método de área de desborde por separado
A. utiliza una segunda función de hash para ubicar los registros en saturación de un archivo
B. ubica los registros lo más próximo posible a su dirección base
C. evita generar zonas contiguas de nodos en overflow
D. todas las anteriores son validas
E. las opciones a y b son verdaderas
F. las opciones a y c son verdaderas
G. las opciones b y c son verdaderas
H. ninguna de las anteriores

## 68. el hashing extensible
A. afecta a la densidad de empaquetamiento
B. puede afectar a la densidad de empaquetamiento
C. afecta la densidad de empaquetamiento sólo en casos especiales
D. afecta la densidad de empaquetamiento en la mayoría de los casos
E. todas las anteriores
F. algunas de las anteriores
G. ninguna de las anteriores

## 69. a partir de un archivo dispersado con hashing extensible
A. siempre es posible agregar elementos al archivo
B. algunas veces es posible agregar elementos al archivo
C. se puede utilizar dispersión doble para tratar registros en saturación
D. no se puede utilizar saturación progresiva para tratar registros en saturación
E. algunas de las anteriores
F. ninguna de las anteriores

## 70. un archivo tratado con hash estático que tiene una densidad del 10%
A. tiene mucha fragmentación interna
B. tiene mucha fragmentación externa
C. presenta un nivel de colisiones bajo
D. presenta un nivel de overflow bajo
E. todas las anteriores
F. by c son correctas
G. ay c son correctas
H. a, cyd son correctas
I. b, c y d son correctas
J. ninguna

## 71. cuando una clave X y otra clave Y generar por función de dispersión diferente dirección entonces
A. una de las dos no será almacenada en el archivo
B. se puede producir un desborde
C. se produce una colisión
D. hay más de una correcta
E. ninguna

## 72. cuál de los siguientes parámetros afecta la eficiencia de la dispersión
A. cantidad de elementos
B. cantidad de espacio
C. densidad de empaquetamiento
D. función de dispersión
E. algoritmos para el tratamiento de registros sinónimos
F. todas
G. algunas
H. ninguna

## 73. el hash con espacio de direccionamiento estático
A. puede tener densidad de empaquetamiento menor que uno
B. puede tener un tratamiento de desbordes
C. puede tener una función aleatoria y uniforme
D. todas las anteriores
E. ayb
F. ayc
G. byc
H. ninguna

## 74. el método de área de desborde por separado
A. usa una segunda función para ubicar los registros en saturación de un archivo
B. ubica los registros lo más próximo posible a su dirección base
C. evita generar zonas contiguas de nodos en overflow
D. todas las anteriores son válidas
E. a y b
F. ayc
G. byc
H. ninguna

## 75. el método de área de desborde separada
A. reubica los registros en overflow
B. usa una segunda función de hash en caso de ser necesaria
C. puede generar áreas de overflow dentro del archivo
D. todas las anteriores
E. algunas
F. ninguna

## 76. el hashing extensible
A. afecta a la densidad de empaquetamiento
B. puede afectar a la densidad de empaquetamiento
C. afecta la densidad de empaquetamiento solo en casos especiales
D. afecta la densidad de empaquetamiento en la mayoría de los casos
E. todas las anteriores
F. algunas
G. ninguna

## 77. si tiene una política de hash con espacio de direccionamiento dinámico a. la densidad de empaquetamiento puede ser mayor que 1
A. la densidad de empaquetamiento puede ser mayor que 1
B. cuando la DE supera el 75% se debe reacomodar el archivo
C. cuando la DE supera el 75% se debe usar más espacio para nodos
D. cuando la DE supera el 75$ debe activarse una política de tratamiento de overflow como por ejemplo área de desborde separado
E. algunas
F. ninguna

## 78. la eficiencia de busqueda de un registro en un archivo organizado mediante dispersión dinámica
A. es de orden lineal
B. tiende a uno
C. siempre es uno
D. es de orden logaritmico
E. algunas
F. ninguno

## 79. el hash con espacio de direccionamiento estático
A. puede tener densidad de empaquetamiento menor que uno
B. puede tener un tratamiento de desbordes
C. puede tener una función aleatoria y uniforme
D. todas de las anteriores
E. las opciones a y b son correctas
F. las opciones a y c son correctas
G. las opciones b y c son correctas
H. ninguna de las anteriores son correctas

## 80. cuáles de los siguientes parámetros no corresponde a hashing
A. función de hash
B. tamaño del nodo (capacidad para almacenar registros)
C. densidad de busqueda
D. forma de tratar los desbordes
E. todas las anteriores corresponden

## 81. cuál de los siguientes parámetros afecta la eficiencia de la dispersión
A. cantidad de elementos del archivo
B. cantidad de espacio para almacenar el archivo
C. densidad de empaquetamiento
D. función de dispersión
E. algoritmos para el tratamiento de registros sinónimos
F. todas las anteriores
G. algunas de las anteriores
H. ninguna de las anteriores

## 82. un archivo tratado con hash estático, que tiene una densidad de empaquetamiento del 10%
A. tiene mucha fragmentación interna
B. tiene mucha fragmentación externa
C. presenta un nivel de colisiones bajo
D. presenta un nivel de overflow bajo
E. todas las anteriores son correctas
F. las opciones b y c son correctas
G. las opciones a y c son correctas
H. las opciones a, c y d son correctas
I. las opciones b, c y d son correctas
J. ninguna opción es correcta

## 83. la función de hashing
A. afecta a la densidad de empaquetamiento
B. puede afectar a la densidad de empaquetamiento
C. afecta la densidad de empaquetamiento sólo en casos especiales
D. afecta la densidad de empaquetamiento en la mayoría de los casos
E. todas las anteriores
F. algunas de las anteriores
G. ninguna de las anteriores

## 84. la técnica de área de desborde por separado:
A. utiliza un área de memoria separada para las claves en overflow
B. reduce la densidad de empaquetamiento
C. utiliza una segunda función de dispersión siempre que se desee almacenar un registro en un archivo
D. solo se aplica a la dispersión extensible
E. ayuda a predecir la cantidad de claves en overflow
F. hay más de una opción correcta
G. ninguna de las opciones anteriores es correcta

## 85. el método de área de desborde separada
A. reubica los registros en overflow
B. utiliza una segunda función de hash en caso de ser necesaria
C. puede generar áreas de overflow dentro del archivo
D. todas las anteriores son validas
E. algunas de las anteriores
F. ninguna de las anteriores
