# Matriz de respuesta — revisiones 1 y 2 (MLWA)

Manuscrito: *Physics-Informed Negative Sampling for Anomaly Detection in Buck-Converter Frequency Responses under Variable Load*. Las secciones citadas corresponden a la versión revisada de `main.tex`.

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
| I4 | Estado del arte y resultados anticipados. | Se eliminaron «three standard approaches break down» y el 13 %. El estado del arte se organiza por qué se mide, qué se conoce y qué se infiere. | parcial: una revisión bibliográfica más amplia queda a criterio de los autores |
| I5 | Estilo de contribuciones. | Tres contribuciones numeradas en prosa, sin negritas. | hecho |
| I6 | Figura inicial fuera de lugar. | La introducción no tiene figuras. El circuito está en §3.1 y el esquema de método abre §4. | hecho |
| I7 | Unificar tipografía de figuras. | Todas las figuras conceptuales y de resultados (Fig. 1, 3–9, A.1 y resumen gráfico) usan Computer Modern. | parcial: la Fig. 2 es un binario heredado en sans-serif; su función actual del repositorio de código dibuja otros casos de fallo en el panel (a), por lo que no se ha sustituido |
| I8 | Signos y distancias poco claros en el esquema. | La figura de método identifica ancla, positivo, negativo, banco, puntuación y umbral. §4.3 define z(X) y a(X). | hecho |
| R1 | ¿Related Work dentro de la introducción? | Se mantiene separado y cierra con la pregunta abierta. | hecho (decisión razonada) |
| R2 | «plant FRA with digital PRBS excitation» poco claro. | Reescrito y acompañado de la precisión de que los datos son barridos AC de pequeña señal en PSIM. | hecho |
| R3 | Más detalle de trabajos previos. | Añadida Beohar et al. (2018) según su título y distinguido CARLA completo del generador heurístico propio. | parcial |
| B1 | La tabla 1 está bien. | Se mantiene, con el pie corregido sobre la banda de guarda. | hecho |
| B2 | Explicar el hipercubo latino y los bloques de fallos. | §3.1 explica estratos y permutaciones; §5.1 da 60 configuraciones por modo, probabilidad 0,12 y los recuentos resultantes. | hecho |
| B3 | §3.3 demasiado breve. | Incluye observabilidad de interruptores, corrección C8 e invariancia de escala con el ejemplo λ = 1,4 en prosa. | hecho |
| M1 | Metodología fragmentada y con negritas. | Figura conceptual de entrenamiento y detección, explicación de la salida y cero `\textbf` en el cuerpo. | hecho |
| M2 | Justificar las opciones. | Se justifican coordenadas cartesianas, carga nominal, autoatención, 5-NN como elección empírica y percentil 97,5 como objetivo nominal. | hecho |
| E1 | Los cuatro conjuntos, mejor en tabla y un párrafo. | Tabla `tab:datasets` y un único párrafo en §5.1. | hecho |
| S1 | Evitar preguntas al inicio de resultados. | Todos los títulos de §6 son declarativos. | hecho |
| S2 | Demasiados datos y pocas conclusiones. | §6 se organiza en siete mensajes con interpretación; ruido completo, LOFO y auditoría de pares están en el apéndice, y la atribución se resume en §6.7. | hecho |
| D1 | Ubicación de la discusión. | Se mantiene una discusión breve y separada, opción admitida por la guía de estilo. | hecho |
| D2 | Comparación con otros métodos en la conclusión. | La conclusión compara solo protocolos medidos; la diferencia de alcance frente a Miao et al. se explica en §7.1. | hecho |

## 2. Dictamen de revisor

| # | Punto | Acción realizada | Estado |
|---|---|---|---|
| D1.1 | Las diez semillas comparten partición; p mide consistencia entre entrenamientos. | Declarado en §5.2. | hecho |
| D1.2 | Once operaciones sobre canales estandarizados y escalas 50,25 / 3,57 / 1,45. | Descritas en §5.2; la salvedad se recoge en §6.1 y §7.4. | hecho (texto) |
| D1.3 | Control con negativos equiparados en escala, suavidad y energía por bandas. | Declarado como control necesario en §7.4. | **pendiente de experimento nuevo**: perturbaciones suaves antes de estandarizar, norma y energía equiparadas, y diez semillas emparejadas en limpio y 0,15 dB |
| D1.4 | Corregir operaciones expresadas incorrectamente como grados o dB. | El texto ya distingue el desplazamiento estandarizado de un giro físico de fase. | **pendiente** en la implementación del generador |
| D2.1 | F1 depende de la mezcla; referencia trivial 0,8077. | §6.1 la indica y prioriza recall por modo y AP. | hecho |
| D2.2 | Sensibilidad, falsas alarmas y VPP al umbral fijado. | Tabla `tab:operating_points`, §5.2 y §6.4. | hecho |
| D2.3 | Falsas alarmas por carga (19,7 % frente a 2,7 %). | §6.4, como análisis exploratorio. | hecho |
| D2.4 | Separar sanos de parada temprana y calibración o cuantificar la sensibilidad. | El doble uso se declara en §4.3 y §6.4. | **pendiente de experimento nuevo**: recalibración con sanos reservados y análisis de incertidumbre del umbral |
| D2.5 | Incertidumbre agrupando semillas; Wilson no explica el 8,3 %. | §6.4 distingue incertidumbre binomial, promedio de semillas y percentil de calibración. | parcial: falta un bootstrap por estado |
| D2.6 | Intervalos por modo anunciados. | Se retiró la promesa no respaldada de §5.2. | **pendiente** si se desea publicar esos intervalos |
| D3.1 | Ranking y umbral juntos en el holdout. | §6.5 presenta AP y FPR en limpio y recalibrado (41,0 %, 52,6 %, 35,2 %, 44,1 %). | hecho |
| D3.2 | Ledoit–Wolf frente a 5-NN sobre las mismas proyecciones en holdout. | §7.3 lo plantea; 0,9504 se limita al test principal. | **pendiente de experimento nuevo** con los cinco modelos de cada escenario |
| D3.3 | El ajuste SSA admite el hueco y el generador conserva 4 Ω. | Explicitado en §5.2 y §6.5 (C12). | hecho |
| D4.1 | Distinguir carga conocida de carga y unidad conocidas. | §6.6 compara cociente nominal, solo carga y oráculo de carga y unidad, incluidos los subconjuntos no nominales. | hecho |
| D4.2 | Corregir «< 0,08 % para cada par». | §6.6: medianas ≤ 0,074 %, 6/135 por encima de 0,08 % y máximo 0,160 %. | hecho |
| D4.3 | Alineación como hipótesis; control de 70 µF. | §6.6 declara la invariancia del coseno y presenta el control como contraejemplo a una regla simple. | hecho |
| D4.4 | Reescalar el cambio sintético manteniendo la dirección. | Propuesto en §7.4. | **pendiente de experimento nuevo** |
| D4.5 | El 5 % de R_ds1 a 8 Ω es específico del detector. | §6.6 añade SSA uniforme 66,7 % y Ledoit–Wolf 16,7 %, con umbrales propios. | hecho |
| D4.6 | Comparación a igual tasa de falsas alarmas para esos casos. | No se presenta como realizada. | **pendiente** de cálculo |
| D4.7 | Gradientes corregidos y mismos casos en atribución. | §6.7 y apéndice usan 2,92 / 2,24 / 0,85 y limitan la interpretación a evidencia cualitativa. La Fig. A.1(b) dibuja los tres regímenes sobre todos los barridos de test; las curvas por modo de fallo se rotulan aparte y el pie indica que el modelo solo de reconstrucción se puntúa en su espacio latente. | parcial: la comparación sobre los mismos casos y en el mismo espacio de puntuación no está realizada |
| D4.8 | Sensibilidad al ruido en dB y grados. | El apéndice advierte que los gradientes usan coordenadas cartesianas estandarizadas. | **pendiente** de cálculo |
| D4.9 | Invariancia analítica de escala. | §3.3 contiene la transformación, el ejemplo λ = 1,4 y sus límites, sin tabla adicional. | hecho |
| D5.1 | Nombrar método, rango y nivel; AP congelado/recalibrado. | Resumen, §6.3, §7.1 y carta distinguen los protocolos y valores 0,9009 / 0,8843. | hecho |
| D5.2 | Varias realizaciones de ruido emparejadas. | §5.2 declara una realización por nivel y §7.4 marca su alcance. | **pendiente de experimento nuevo** |
| D5.3 | Perturbación correlacionada o alcance limitado a ruido gaussiano sintético. | El alcance se declara desde el resumen; no se hacen afirmaciones de realismo instrumental. | parcial: **pendiente de experimento nuevo** con ganancia común o retardo |
| D5.4 | Conocimiento previo y selección histórica de arquitectura. | §5.1 distingue selección previa, ajuste con sanos y calibración. | hecho |
| D5.5 | No reclamar detección incipiente. | §6.5 y §7.4 indican 29,7 % en banda de guarda. | hecho |
| D5.6 | Dividir la tabla 7 y reducir benchmark. | Se usan `tab:independent_cohort` y `tab:load_holdout`; el benchmark no incluye tiempos ni PCA d=10. | hecho |
| D5.7 | Mantener ESR, falsos positivos y resultados adversos. | Se conservan en §6.2–§6.6 y en las tablas. | hecho |

## 3. Correcciones factuales verificadas C1–C12

| # | Aplicación en la versión revisada | Estado |
|---|---|---|
| C1 | Resumen y §6.3 nombran método, rango y nivel: 100/100, 96/100, 11/100, 94/100 y 5/100 según corresponda; carta y highlights no generalizan. | hecho |
| C2 | §6.3 etiqueta AP 0,9009 como congelada y 0,8843 como recalibrada. | hecho |
| C3 | §6.6 incluye mediana global 0,038 %, medianas ≤ 0,074 %, 6/135 y máximo 0,160 %. | hecho |
| C4 | §3.3 demuestra la ambigüedad λ = 1,4 en prosa; §6.2 elimina cualquier garantía universal de residuo. | hecho |
| C5 | §6.7 y apéndice distinguen enriquecimiento de atención 2,73 / 2,68 y gradientes 2,92 / 2,24 / 0,85. | hecho |
| C6 | §6.4 usa Wilson 4,1–15,0 % para 8/100 y explica qué no cubre. | hecho |
| C7 | El pie de la tabla 1 indica que la banda de guarda es solo de evaluación, con puntos medios en pares e intervalos en la cohorte independiente. | hecho |
| C8 | §3.3 atribuye la escala aproximada 1/R a la pérdida relativa y a la corriente, no al divisor. | hecho |
| C9 | §5.2 describe once operaciones, canales estandarizados y escalas; §7.4 mantiene pendiente el control equiparado. | hecho |
| C10 | §3.2 distingue 9,1 dB nominal de la dispersión central 8,5 dB y la varianza explicada del 97 %. | hecho |
| C11 | §4.3 y §6.4 declaran el doble uso de los 100 sanos de validación y excluyen etiquetas de test. | hecho |
| C12 | §5.2 y §6.5 precisan que se excluyen observaciones, no el conocimiento físico del hueco ni el modelo a 4 Ω. | hecho |

## 4. Correcciones de la segunda ronda

| # | Acción | Estado |
|---|---|---|
| R2.1 | §6.5 limita las falsas alarmas a 8–10 Ω a Transformer 33 %, Ledoit–Wolf 60 % y SSA uniforme 67 %, y añade la excepción healthy-RMS 0/15. | hecho |
| R2.2 | §6.5 distingue SSA uniforme congelado (marca todo) de recalibrado (ninguna detección ESR en banda de guarda). | hecho |
| R2.3 | §6.5 separa el «todos > 40 %» de extrapolación limpia de las tasas recalibradas 30,35 / 44,78 / 22,89 / 14,93 %. | hecho |
| R2.4 | §5.1 limita el ajuste con sanos a detectores one-class y excluye explícitamente al comparador supervisado. | hecho |
| R2.5 | §6.5 diferencia evaluación limpia congelada de evaluación con ruido recalibrada. | hecho |
| R2.6 | §6.6 atribuye la discrepancia principalmente a carga desconocida y tolerancias, e identifica las medianas por modo y carga. | hecho |
| R2.7 | Se ordenaron las llamadas a figuras; Fig. 2(b) se cita en §3.2, la ablación se cita en §6.1, cada float se coloca tras su primera cita (`flafter`) y los floats del apéndice se vacían antes de las referencias. | hecho |
| R2.8 | Se redujeron §1–§8, se comprimió §5.1, se convirtió la ambigüedad de escala en prosa y se agruparon limitaciones en §7.4. | hecho |
| R2.9 | Se revisaron siglas y grafía US; PRBS, SSA, TPR, FPR, MSE, RMS, RBF, ROC-AUC, ADC, PCB, SiC, PPV y AP se definen en su primer uso; MSE, 5-NN y SD también en los primeros pies que los usan. | hecho |
| R2.10 | Resumen no estructurado de aproximadamente 209 palabras, sin perder C1/C2. | hecho |
| R2.11 | Eliminada la latencia de 14 ms por carecer de respaldo en los resultados archivados. | hecho |
| R2.12 | §1 indica los requisitos de despliegue y divide las frases extensas. | hecho |
| R2.13 | §6.1 y los pies de tabla identifican 0,9417 / 0,9407 / 0,9415 con la ablación emparejada canónica, la repetición limpia del estudio de ruido y el control de puntuadores, todos sobre las mismas diez semillas. | hecho |
| R2.14 | Bibliografía: ordenación explícita de van den Oord y artículo 113910 de Toussi en `pages`; README con inventarios actualizados. | hecho |
| R3.1 | El régimen recalibrado mantiene todos los ajustes limpios (pesos, bases PCA, estadísticos de Ledoit–Wolf) y solo recalcula umbrales y banco; el reajuste de PCA con ruido se presenta como control aparte. | hecho |
| R3.2 | Interpolación: el 0–2 % de falsas alarmas se limita a Ledoit–Wolf, PCA y ambos ajustes SSA; extrapolación recalibrada: entre Ledoit–Wolf, PCA y los dos ajustes SSA, solo PCA sigue por encima del 40 % (44,78 %); el Transformer SSA queda en 44,1 %. | hecho |
| R3.3 | Ejemplo de ambigüedad de escala con $C = 117/1{,}4 \approx 83{,}6$ µF y tolerancia 10⁻¹³ con valores sin redondear; coseno del control a 4 Ω 0,9999996. | hecho |
| R3.4 | Fig. A.1(b): curva principal sobre todo el test (0,85×, coherente con el texto), curvas por modo rotuladas aparte y espacio de puntuación del modelo de reconstrucción indicado en el pie. | hecho |
| R3.5 | Tablas del cuerpo sin `\resizebox`, Tabla 5 en dos bloques; cabecera de la Tabla A.3 corregida; figuras de resultados redimensionadas al ancho de inclusión para que leyendas y anotaciones sean legibles; resumen gráfico retocado. | hecho |
| R3.6 | Reproducibilidad: código publicado como `mlwa-v1.2` (commit `9e3871e`), con los scripts y resultados nuevos de esta revisión. El artículo enlaza solo a los repositorios de código y datos, sin versión ni referencias a código. | hecho |
| R3.7 | Declaraciones de financiación y de uso de IA generativa exigidas por la revista. | **pendiente**: decisión de los autores |

## 5. Decisiones de estilo

- **Citas autor–año.** `elsarticle` con `authoryear` y `elsarticle-harv.bst`; `\citet` para citas narrativas y `\citep` para parentéticas.
- **Resumen.** Un párrafo de aproximadamente 209 palabras, sin referencias ni Ledoit–Wolf.
- **Keywords y highlights.** Se mantienen 6 keywords y 5 viñetas de hasta 85 caracteres.
- **Introducción.** Solo texto, sin símbolos ni figuras; contribuciones numeradas en prosa.
- **Cuerpo.** Cero `\textbf`, títulos declarativos y grafía US.
- **Apéndice A.** Incluye una figura de atribución y cinco tablas: codificadores, puntuadores, ruido completo, LOFO y auditoría de pares.
