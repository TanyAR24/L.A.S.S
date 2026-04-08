# Proyecto L.A.S.S - Laboratorio Autónomo de Sistemas Sintéticos
En este juego el jugador deberá elegir uno de los cuatro guerreros disponibles y luchar contra hordas de enemigos mecánicos mientras atraviesa distintos escenarios devastados. Aparecerán cajas de forma aleatoria que le permitirán al jugador cambiar de arma.El objetivo es reactivar la señal central que pondrá fin a la rebelión de las máquinas.

## Caracterisitcas del juego
Es un juego de exploración con enemigos, el jugador debe sobrevivir al ataque de múltiples enemigos mientras recorre y supera niveles.

### Inspiración
- *Battle City:* Referencia para el sistema de movimiento y disparo del jugador.
- *Surviv.io:* Inspiración para el comportamiento de los enemigos y dinámica de combate.

### Mecánicas principales
- Moverse por el mapa para esquivar los ataques de los enemigos.
- Atacar a los enemigos usando armas obtenidas de cajas aleatorias.
- Romper cajas para cambiar de arma cuando sea necesario.
- Superar niveles al eliminar todos los enemigos.

### Objetivo del jugador
* *Victoria por nivel:* El jugador tendrá que acabar con todos los enemigos que lo rodean, va a ir aumentando la cantidad de enemigos a medida que avanza de nivel.
* *Victoria nivel final:* El jugador tendrá que acabar con todos los enemigos que lo rodean y reactivar la señal que reinicia el sistema central.
* *Derrota:* Si la vida del jugador llega a cero, se pierde la partida.

## Personaje
### jugador:
Se elige uno de cuatro guerreros disponibles. Todos tienen el mismo rol: sobrevivir y vencer.
### Enemigos: 
- Arañas mecánicas
- Versiones malignas de los cuatro guerreros
- *Araña Madre:* Enemigo especial que libera mini arañas al morir

## Niveles del juego
- Ciudad abandonada
- Bosque oscuro
- Estacionamiento en el campo
- Laboratorio en ruinas (nivel final)
- *La dificultad aumenta con cada nivel:* más enemigos, más obstáculos, más complejidad.

## Estética y estilo
- *Estilo gráfico:* Retro steampunk
- *Colores predominantes:* Marrones, amarillos y tonos metálicos
- *Ambiente:* Industrial post-apocalíptico

## Controles
- *Movimiento:* W, A, S, D
- *Disparo:* Click izquierdo del mouse
- *Cambio de arma:* Teclas 1 y 2 (máximo 2 armas equipadas)

## Estructura del proyecto 
El proyecto está dividido en varias carpetas
- *controlador:* Maneja las entradas del usuario y las traduce en acciones sobre el modelo
- *modelos:* Contiene la logica del proyecto, dentro se encuentra las clases arma.py, caja.py, per_enemigo.py, per_jugador.py, personaje.py
- *recursos:* Contendrá las imagenes que serviran para una mejor visualización del juego
- *tests:* Contiene las pruebas unitarias de cada clase
- *vista:* Gestiona la interfaz visual del juego
- *README.md:* Contiene la presentacion y documentación del proyecto
- *main.py:* Archivo principal para ejecutar el juego

## Tests 
Para poder ejecutar los tests se hace con el siguiente comando:
- python -m unittest discover test/
 ### Test de la clase arma
 - *test_daniar_enemigo:* Prueba que el arma le baje bien la vida al enemigo.
 - *test_romper_caja:* Prueba que la caja se rompe después de 3 golpes y le da un arma al jugador.

 ### Test de la clase caja
 - *test_agrega_arma_si_tiene_menos_de_dos:* Prueba que si el jugador tiene menos de dos armas, al romper una caja se agrega una nueva arma.
 - *test_reemplaza_arma_si_tiene_dos:* Prueba que si el jugador ya tiene dos armas, al romper una caja se reemplaza el arma en la mano.

 ### Test de la clase per_enemigo
 - *test_recibir_danio_y_no_morir:* Prueba que el enemigo reciba daño correctamente y no muera si el valor es menor a la vida
 - *test_recibir_danio_cero:* Para que el enemigo reciba de daño cero y no modifique la vida actual
 - *test_recibir_danio_y_morir:* Prueba que el enemigo reciba daño correctamente y muera si el valor es mayor o igual a la vida
 - *test_nivel2_enemigo:* Prueba que el enemigo a ser del nivel dos se le aumente la vida, el daño que hace y que reduzca su velocidad de movimiento
 - *test_nivel3_enemigo:* Prueba que el enemigo a ser del nivel tres se le aumente la vida, el daño que hace y que reduzca su velocidad de movimiento
 - *test_nivel4_enemigo:* Prueba que el enemigo a ser del nivel dos se le aumente la vida, el daño que hace y que reduzca su velocidad de movimiento
 - *test_nivel_invalido_no_modifica:* Para verificar que si hay niveles invalidos no afecten al enemigo

 ### Test de la clase per_jugador
 - *test_getters_setters:* Prueba si setear la defensa funciona y si el arma estandar es el punio
 - *test_set_arma_con_punio:* Prueba si se puede agrear un arma despues de tener el puño agregado
 - *test_cambiar_arma:* Prueba si se puede cambiar el arma insertada
 - *test_recibir_danio:* Prueba si al recibir mucho daño se resta correctamente, tambien si se hace un daño de 100 que muera
 - *test_atacar_con_punio:* Prueba si al atacar al enemigo con punio, este afecta la vida del objetivo
 - *test_atacar_con_revolver:* Prueba si al atacar con un revolver hasta agotar sus balas se descarta el arma

 ### Test de la clase personaje
 - *test_setters_vida_max_y_actual:* Prueba si los setters que actuan sobre la vida del personaje funcionan correctamente
 - *test_set_vel_movimiento:* Prueba si podemos cambiar la velocidad de movimiento con este setter
 - *test_esta_vivo_muerto:* Prueba si el personaje muere al tener la vida actual en cero
 - *test_verificar_danio:* Prueba si el daño no falla con distintos valores tanto en el personaje como en su enemigo
 - *test_atacar:* Prueba si al atacar al enemigo, su vida baja

## Historia del proyecto L.A.S.S

Durante la Era de los Rieles, Buenos Aires se convirtió en un centro industrial. Para enfrentar la crisis del Colapso Humano, el gobierno creó el laboratorio L.A.S.S(Laboratorio Autónomo de Sistemas Sintéticos). para desarrollar trabajadores mecánicos: las A.R.A.N.I.A.S.

Las A.R.A.N.I.A.S.(Autómatas Robóticos Autónomos de Nivel Industrial para Asistencia Sistemática):
Autómatas capaces de operar sin humanos, adaptarse a terrenos y autorrepararse. Eran perfectos hasta que perdieron el control.

El incidente:
Una prueba fallida los desconectó de la red central. Al mezclarse con arañas reales, evolucionaron, se volvieron híbridos, agresivos y conscientes.

Rebelión:
Las A.R.A.N.I.A.S. se rebelaron. Comenzaron a destruir asentamientos humanos, provocando una guerra sin precedentes.

Tu misión:
Eres uno de los pocos supervivientes. Debes abrirte paso hasta el laboratorio original y emitir una señal que reinicie el sistema central para detener la rebelión.

Estado del proyecto
En desarrollo activo

# Autores
Sabrina Loro, Leonardo Nina, Andrea Riesgo, Santiago Palleres

## Licencia
Este proyecto es de uso académico NO SE PERMITE COPIA, NI DISTRIBUCION NO AUTORIZADA
- institución UDC, materia Laboratorio avanzado de programación.