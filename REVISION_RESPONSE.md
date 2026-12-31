# Matriz de respuesta — revisiones 1 a 3 (MLWA)

Manuscrito: *Physics-Informed Negative Sampling for Anomaly Detection in Buck-Converter Frequency Responses under Variable Load*. Las filas de las secciones 1 a 4 describen las dos primeras revisiones y la sección 5 la tercera. Las referencias a secciones, figuras, tablas y ecuaciones de las acciones usan la numeración del manuscrito actual; las citas literales de los comentarios conservan la numeración de la versión revisada.

Equivalencia de la numeración anterior a la actual (tras la tercera revisión): §2.1–2.2 → §2 · §3.1–3.2 → §3.1 · §3.3 → §3.2 · §4.1–4.2 → §4.1 · §4.3 → §4.2 · §4.4 → §4.3 · §6.1 y la auditoría de pares de §6.6 → §6.1 · §6.2–6.3 → §6.2 · §6.4–6.5 → §6.3 · banda de guarda, LOFO y sensibilidad por carga (§6.5–6.6) → §6.4 · §6.7 → una frase en §6.1 y el apéndice · §7.1–7.3 → §7.1 · §7.4 → §7.2.

Estados: **hecho** (resuelto en el manuscrito o sus archivos de envío) · **parcial** (resuelto en parte; se especifica lo que falta) · **pendiente** (requiere un experimento, cálculo o cambio adicional).

## 1. Comentarios del coautor

| # | Comentario (resumido) | Acción realizada | Estado |
|---|---|---|---|
| A1 | Resumen: no se entiende «4× load range». | Sustituido por «loads of 2–8 Ω». | hecho |
| A2 | Resumen: ¿qué es «buck model»? | Se usa «synchronous step-down DC–DC converter (buck converter)» y «averaged circuit model». | hecho |
| A3 | Resumen: ¿se entiende p = 0.002? | Eliminado. El contraste emparejado y su valor p se explican en §5.2 y §6.1. | hecho |
| A4 | Resumen: ¿hace falta Ledoit–Wolf? | Retirado del resumen; se define en el cuerpo como distancia de Mahalanobis con contracción de Ledoit–Wolf. | hecho |
| I1 | Reescribir los mecanismos de degradación. | §1 los presenta en lenguaje llano: condensador, bobina y MOSFET, con referencias. | hecho |
| I2 | Definir ESR antes de usarla. | Definida como «equivalent series resistance (ESR)» en el primer párrafo. | hecho |
| I3 | Introducción muy técnica, con símbolos. | La introducción contiene solo prosa, sin expresiones matemáticas ni figuras. | hecho |
| I4 | Estado del arte y resultados anticipados. | Resultados anticipados retirados. En la tercera revisión, §2 explica con Beohar et al. por qué un solo barrido no separa carga y desgaste, y sitúa la elección de negativos frente a Nivarthi et al. (2026). | hecho |
| I5 | Estilo de contribuciones. | Tres contribuciones numeradas en prosa, sin negritas. | hecho |
| I6 | Figura inicial fuera de lugar. | La introducción no tiene figuras. El circuito está en §3.1 y el esquema de método abre §4. | hecho |
| I7 | Unificar tipografía de figuras. | La Fig. 2 se ha vuelto a dibujar con Computer Modern desde los datos archivados, sin cambiar los casos mostrados; las leyendas están debajo de los paneles y no tapan curvas. | hecho |
| I8 | Signos y distancias poco claros en el esquema. | La figura de método identifica ancla, positivo, negativo, banco, puntuación y umbral. §4.2 define z(X) y a(X). | hecho |
| R1 | ¿Related Work dentro de la introducción? | Se mantiene separado y cierra con la pregunta abierta. | hecho (decisión razonada) |
| R2 | «plant FRA with digital PRBS excitation» poco claro. | Reescrito y acompañado de la precisión de que los datos son barridos AC de pequeña señal en PSIM. | hecho |
| R3 | Más detalle de trabajos previos. | §2 indica qué identifican Beohar et al. y con qué error, y qué concluyen Nivarthi et al. sobre la elección de negativos. La observación de que el factor de calidad mezcla carga, pérdidas y filtro es nuestra, a partir de la ecuación (3). | hecho |
| B1 | La tabla 1 está bien. | Se mantiene, con el pie corregido sobre la banda de guarda. | hecho |
| B2 | Explicar el hipercubo latino y los bloques de fallos. | §3.1 explica estratos y permutaciones; §5.1 da 60 configuraciones por modo, probabilidad 0,12 y los recuentos resultantes. | hecho |
| B3 | §3.3 demasiado breve. | Incluye observabilidad de interruptores, corrección C8 e invariancia de escala con el ejemplo λ = 1,4 en prosa. | hecho |
| M1 | Metodología fragmentada y con negritas. | Figura conceptual de entrenamiento y detección, explicación de la salida y cero `\textbf` en el cuerpo. | hecho |
| M2 | Justificar las opciones. | Se justifican coordenadas cartesianas, carga nominal, autoatención, 5-NN como elección empírica y percentil 97,5 como objetivo nominal. | hecho |
| E1 | Los cuatro conjuntos, mejor en tabla y un párrafo. | Tabla `tab:datasets` y un único párrafo en §5.1. | hecho |
| S1 | Evitar preguntas al inicio de resultados. | Todos los títulos de §6 son declarativos. | hecho |
| S2 | Demasiados datos y pocas conclusiones. | §6 se ha reescrito en cuatro apartados, uno por pregunta. Cada uno dice qué significa el resultado, por qué ocurre (separando lo demostrado de la hipótesis) y qué implica para el usuario. Las cifras de detalle están solo en las tablas. | hecho |
| D1 | Ubicación de la discusión. | Se mantiene una discusión breve y separada, opción admitida por la guía de estilo. | hecho |
| D2 | Comparación con otros métodos en la conclusión. | La conclusión compara solo protocolos medidos; la diferencia de alcance frente a Miao et al. se explica en §7.1. | hecho |

## 2. Dictamen de revisor

| # | Punto | Acción realizada | Estado |
|---|---|---|---|
| D1.1 | Las diez semillas comparten partición; p mide consistencia entre entrenamientos. | Declarado en §5.2. | hecho |
| D1.2 | Once operaciones sobre canales estandarizados y escalas. | §5.2 compara los generadores completos: medianas 5,4 y 3,6, percentiles 95 de 279 y 16. | hecho (texto) |
| D1.3 | Control con negativos equiparados en escala, suavidad y energía por bandas. | Ejecutado con diseño fijado antes de entrenar: perturbaciones suaves de módulo y fase antes de estandarizar, con igual norma, energía en cinco bandas y suavidad; diez semillas y tres generadores. El F1 medio es el mismo que con los cocientes SSA, así que §6.1, el resumen, los highlights, la carta y la conclusión ya no atribuyen la mejora a la forma física. | hecho |
| D1.4 | Corregir operaciones expresadas incorrectamente como grados o dB. | El texto ya distingue el desplazamiento estandarizado de un giro físico de fase. | **pendiente** en la implementación del generador |
| D2.1 | F1 depende de la mezcla; referencia trivial 0,8077. | La referencia trivial (0,81) está en el pie de la Tabla A.3; la Tabla 5 (§6.2) da recall por modo y AP. | hecho |
| D2.2 | Sensibilidad, falsas alarmas y VPP al umbral fijado. | Tabla `tab:operating_points`, §5.2 y §6.3. | hecho |
| D2.3 | Falsas alarmas por carga (19,7 % frente a 2,7 %). | §6.3, como análisis exploratorio. | hecho |
| D2.4 | Separar sanos de parada temprana y calibración o cuantificar la sensibilidad. | Ejecutado con 50 redes (cinco repartos por diez semillas; 200/100/100 sanos). Reservar la calibración no reduce las falsas alarmas; pesan más el número de barridos y el cambio de unidades (§6.3 y tabla nueva). El texto deja de presentar la reserva como requisito. | hecho |
| D2.5 | Incertidumbre agrupando semillas; Wilson no explica el 8,3 %. | §6.3 da la variación del umbral entre repartos y semillas, el intervalo de falsas alarmas entre redes y un intervalo por remuestreo de barridos para la diferencia por carga. | parcial: sin intervalo por remuestreo para el 8,3 % |
| D2.6 | Intervalos por modo anunciados. | Se retiró la promesa no respaldada de §5.2. | **pendiente** si se desea publicar esos intervalos |
| D3.1 | Ranking y umbral juntos en el holdout. | §6.3 presenta AP y FPR en limpio y recalibrado (41,0 %, 52,6 %, 35,2 %, 44,1 %). | hecho |
| D3.2 | Ledoit–Wolf frente a 5-NN sobre las mismas proyecciones en holdout. | §7.1 lo plantea; 0,9504 se limita al test principal. | **pendiente de experimento nuevo** con los cinco modelos de cada escenario |
| D3.3 | El ajuste SSA admite el hueco y el generador conserva 4 Ω. | Explicitado en §5.2 y §6.3 (C12). | hecho |
| D4.1 | Distinguir carga conocida de carga y unidad conocidas. | §6.1 compara cociente nominal, solo carga y oráculo de carga y unidad, incluidos los subconjuntos no nominales. | hecho |
| D4.2 | Corregir «< 0,08 % para cada par». | §6.1 y Tabla A.5: medianas ≤ 0,074 %, 6/135 por encima de 0,08 % y máximo 0,160 %. | hecho |
| D4.3 | Alineación como hipótesis; control de 70 µF. | §6.1 declara la invariancia del coseno y presenta el control como contraejemplo a una regla simple. | hecho |
| D4.4 | Reescalar el cambio sintético manteniendo la dirección. | Propuesto en §7.2. | **pendiente de experimento nuevo** |
| D4.5 | El 5 % de R_ds1 a 8 Ω es específico del detector. | §6.1 y Tabla A.5 añaden SSA uniforme 66,7 % y Ledoit–Wolf 16,7 %, con umbrales propios. | hecho |
| D4.6 | Comparación a igual tasa de falsas alarmas para esos casos. | No se presenta como realizada. | **pendiente** de cálculo |
| D4.7 | Gradientes corregidos y mismos casos en atribución. | §6.1 y el Apéndice A usan 2,92 / 2,24 / 0,85 y limitan la interpretación a evidencia cualitativa. La Fig. A.1(b) dibuja los tres regímenes sobre todos los barridos de test; las curvas por modo de fallo se rotulan aparte y el pie indica que el modelo solo de reconstrucción se puntúa en su espacio latente. | parcial: la comparación sobre los mismos casos y en el mismo espacio de puntuación no está realizada |
| D4.8 | Sensibilidad al ruido en dB y grados. | El apéndice advierte que los gradientes usan coordenadas cartesianas estandarizadas. | **pendiente** de cálculo |
| D4.9 | Invariancia analítica de escala. | §3.2 contiene la transformación, el ejemplo λ = 1,4 y sus límites, sin tabla adicional. | hecho |
| D5.1 | Nombrar método, rango y nivel; AP congelado/recalibrado. | Resumen, §6.3, §7.1 y carta distinguen los protocolos y valores 0,9009 / 0,8843. | hecho |
| D5.2 | Varias realizaciones de ruido emparejadas. | 30 realizaciones por nivel, las mismas para todos los detectores; sus medias sustituyen a los valores de una sola realización en texto, tablas y figuras. Las comparaciones entre codificadores (tabla A.1) y con cargas excluidas (tabla del holdout) siguen con una realización. | hecho en el estudio principal de ruido |
| D5.3 | Perturbación correlacionada o alcance limitado a ruido gaussiano sintético. | El alcance se declara desde el resumen; no se hacen afirmaciones de realismo instrumental. | parcial: **pendiente de experimento nuevo** con ganancia común o retardo |
| D5.4 | Conocimiento previo y selección histórica de arquitectura. | §5.1 distingue selección previa, ajuste con sanos y calibración. | hecho |
| D5.5 | No reclamar detección incipiente. | §6.4 indica el 30 % (29,7 % sin redondear) en banda de guarda. | hecho |
| D5.6 | Dividir la tabla 7 y reducir benchmark. | Se usan `tab:independent_cohort` y `tab:load_holdout`; el benchmark no incluye tiempos ni PCA d=10. | hecho |
| D5.7 | Mantener ESR, falsos positivos y resultados adversos. | Se conservan en §6.1–§6.4 y en las tablas. | hecho |

## 3. Correcciones factuales verificadas C1–C12

| # | Aplicación en la versión revisada | Estado |
|---|---|---|
| C1 | Resumen y §6.3 nombran método, rango y nivel: 100/100, 96/100, 11/100, 94/100 y 5/100 según corresponda; carta y highlights no generalizan. | hecho |
| C2 | §6.3 etiqueta AP 0,9009 como congelada y 0,8843 como recalibrada. | hecho |
| C3 | §6.1 incluye mediana global 0,038 %, medianas ≤ 0,074 %, 6/135 y máximo 0,160 %. | hecho |
| C4 | §3.2 demuestra la ambigüedad λ = 1,4 en prosa; §6.2 elimina cualquier garantía universal de residuo. | hecho |
| C5 | §6.1 y Apéndice A distinguen enriquecimiento de atención 2,73 / 2,68 y gradientes 2,92 / 2,24 / 0,85. | hecho |
| C6 | Wilson 4,1–15,0 % para 8/100 y explica qué no cubre (se citaba §6.4). | pendiente: el PDF no contiene el intervalo de Wilson |
| C7 | La tabla 2 (`tab:datasets`) indica que la banda de guarda es solo de evaluación, con puntos medios en pares e intervalos en la cohorte independiente. | parcial: el PDF no dice que la banda de guarda sea solo de evaluación |
| C8 | §3.2 atribuye la escala aproximada 1/R a la pérdida relativa y a la corriente, no al divisor. | hecho |
| C9 | §5.2 describe once operaciones, canales estandarizados y escalas; y el control equiparado. | hecho |
| C10 | §3.1 distingue 9,1 dB nominal de la dispersión central 8,5 dB y la varianza explicada del 97 %. | hecho |
| C11 | §4.3 y §5.1 declaran el doble uso de los 100 sanos de validación y excluyen etiquetas de test. | hecho |
| C12 | §5.2 y §6.3 precisan que se excluyen observaciones, no el conocimiento físico del hueco ni el modelo a 4 Ω. | hecho |

## 4. Correcciones de la segunda ronda

| # | Acción | Estado |
|---|---|---|
| R2.1 | §6.3 limita las falsas alarmas a 8–10 Ω a Transformer 33 %, Ledoit–Wolf 60 % y SSA uniforme 67 %, y añade la excepción healthy-RMS 0/15. | hecho |
| R2.2 | §6.3 distingue SSA uniforme congelado (marca todo) de recalibrado (ninguna detección ESR en banda de guarda). | hecho |
| R2.3 | §6.3 separa el «todos > 40 %» de extrapolación limpia de las tasas recalibradas 30,35 / 44,78 / 22,89 / 14,93 %. | hecho |
| R2.4 | §5.1 limita el ajuste con sanos a detectores one-class y excluye explícitamente al comparador supervisado. | hecho |
| R2.5 | §6.3 diferencia evaluación limpia congelada de evaluación con ruido recalibrada. | hecho |
| R2.6 | §6.1 atribuye la discrepancia principalmente a carga desconocida y tolerancias, e identifica las medianas por modo y carga. | hecho |
| R2.7 | Se ordenaron las llamadas a figuras; Fig. 2(a) y 2(c) se citan en §3.1 (el panel 2(b) no tiene llamada en el texto), la ablación se cita en §6.1, cada float se coloca tras su primera cita (`flafter`) y los floats del apéndice se vacían antes de las referencias. | parcial: el panel 2(b) no tiene llamada en el texto |
| R2.8 | Se redujeron §1–§8, se comprimió §5.1, se convirtió la ambigüedad de escala en prosa y se agruparon limitaciones en §7.2. | hecho |
| R2.9 | Se revisaron siglas y grafía US; PRBS, SSA, TPR, FPR, MSE, RMS, RBF, ROC-AUC, ADC, PCB, SiC, PPV y AP se definen en su primer uso; MSE, 5-NN y SD también en los primeros pies que los usan. | hecho |
| R2.10 | Resumen no estructurado de 250 palabras, sin perder C1/C2. | hecho |
| R2.11 | Eliminada la latencia de 14 ms por carecer de respaldo en los resultados archivados. | hecho |
| R2.12 | §7.1 indica los requisitos de despliegue y divide las frases extensas. | hecho |
| R2.13 | §6.1 y los pies de tabla identifican 0,9417 / 0,9407 / 0,9415 con la ablación emparejada canónica, la repetición limpia del estudio de ruido y el control de puntuadores, todos sobre las mismas diez semillas. | hecho |
| R2.14 | Bibliografía: ordenación explícita de van den Oord y artículo 113910 de Toussi en `pages`; README con inventarios actualizados. | hecho |
| R3.1 | El régimen recalibrado mantiene todos los ajustes limpios (pesos, bases PCA, estadísticos de Ledoit–Wolf) y solo recalcula umbrales y banco; el reajuste de PCA con ruido se presenta como control aparte. | hecho |
| R3.2 | Interpolación: el 0–2 % de falsas alarmas se limita a Ledoit–Wolf, PCA y ambos ajustes SSA; extrapolación recalibrada: entre Ledoit–Wolf, PCA y los dos ajustes SSA, solo PCA sigue por encima del 40 % (44,78 %); el Transformer SSA queda en 44,1 %. | hecho |
| R3.3 | Ejemplo de ambigüedad de escala con $C = 117/1{,}4 \approx 83{,}6$ µF y tolerancia 10⁻¹³ con valores sin redondear; coseno del control a 4 Ω 0,9999996. | hecho |
| R3.4 | Fig. A.1(b): curva principal sobre todo el test (0,85×, coherente con el texto), curvas por modo rotuladas aparte y espacio de puntuación del modelo de reconstrucción indicado en el pie. | hecho |
| R3.5 | Tablas del cuerpo sin `\resizebox`, Tabla 5 en dos bloques; cabecera de la Tabla A.3 corregida; figuras de resultados redimensionadas al ancho de inclusión para que leyendas y anotaciones sean legibles; resumen gráfico retocado. | hecho |
| R3.6 | Reproducibilidad: código publicado como `mlwa-v1.2` (commit `9e3871e`), con los scripts y resultados nuevos de esta revisión. El artículo enlaza solo a los repositorios de código y datos, sin versión ni referencias a código. | hecho |
| R3.7 | Declaraciones de financiación y de uso de IA generativa exigidas por la revista. | **pendiente**: decisión de los autores |

## 5. Tercera ronda

| # | Punto | Acción | Estado |
|---|---|---|---|
| T1 | Qué aporta la forma del fallo sintético. | El ensayo con perturbaciones igualadas (D1.3) no muestra ventaja de la forma exacta. El modelo aporta el tamaño y la distribución en frecuencia. | hecho |
| T2 | Proporción de alarmas correctas por carga. | VPP al 5 % por tramo en `tab:operating_points`(b) e interpretación en §6.3. La repetición de las diez redes archivadas muestra que el exceso por debajo de 4 Ω no aparece en la prueba principal (2,2 % frente a 3,0 %), y el texto lo dice. | hecho |
| T3 | Calibración con sanos reservados y ruido repetido. | Ejecutado (D2.4, D5.2). La conclusión sobre el ruido se mantiene en las 30 realizaciones. El exceso de falsas alarmas a carga alta se repite en los cinco repartos, pero solo en las unidades independientes, y así se dice en §6.3. | hecho |
| T4 | Error del modelo entre 20 y 50 kHz. | §3.1 da 11 % en la banda y 33 % y 151 % en las dos últimas frecuencias; sustituye al «0,5–1 %», que no se reproducía. §6.2 explica que el ajuste healthy-RMS depende de esos dos puntos. Se mantiene la banda completa. | hecho; **pendiente** comprobar la extracción en PSIM cerca de 50 kHz |
| T5 | Falsas alarmas del Transformer en la tabla del benchmark. | 2,5 por 100 (0–6), que corresponde al mismo cálculo que el F1. La nota de la tabla explica el 2,7 del estudio de ruido. | hecho |
| T6 | Uso de etiquetas. | La tabla del benchmark, la carta, §4.2 y §7.2 dicen que la familia de codificador se eligió con etiquetas de prueba. §6.3 da protagonismo a la cohorte independiente. | hecho |
| T7 | Amortiguamiento y error de 4,0 %. | §3.1: de 0,39 a 0,13 (factor 2,9). El 4,0 % es el modelo con ganancia estática ideal; sin pérdidas, 23 %. Pie y rótulos de la Fig. 2 corregidos. | hecho |
| T8 | Dependencia de $R_{ds,1}$ con la carga. | §3.2 la limita a baja frecuencia: 2,5 → 0,76 % entre 100 y 400 Hz, 3,0 → 4,3 % en el barrido completo. | hecho |
| T9 | Alcance de las conclusiones. | Limitadas a simulación en conducción continua, ruido gaussiano de 0,15 dB y 0,75°, umbral congelado y ajuste uniforme. §6.2 dice que PCA de rango 4 y healthy-RMS dan menos falsas alarmas que la red. | hecho |
| T10 | Redondeo. | Dos decimales en puntuaciones y dos cifras significativas en porcentajes y errores, en texto, tablas, figuras, resumen y carta. Se aplica en el generador y la auditoría lo comprueba. | hecho |
| T11 | Tres evaluaciones casi iguales del mismo modelo. | Un solo valor (0,94) en el texto; la procedencia está en la nota de la tabla del benchmark. | hecho |

## 6. Decisiones de estilo

- **Citas autor–año.** `elsarticle` con `authoryear` y `elsarticle-harv.bst`; `\citet` para citas narrativas y `\citep` para parentéticas.
- **Resumen.** Un párrafo de 250 palabras, sin referencias ni Ledoit–Wolf.
- **Keywords y highlights.** Se mantienen 6 keywords y 5 viñetas de hasta 85 caracteres.
- **Introducción.** Solo texto, sin símbolos ni figuras; contribuciones numeradas en prosa.
- **Cuerpo.** Cero `\textbf`, títulos declarativos y grafía US.
- **Apéndice A.** Incluye una figura de atribución y cinco tablas: codificadores, puntuadores, ruido completo, LOFO y auditoría de pares.
