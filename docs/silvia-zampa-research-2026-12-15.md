# Silvia Zampa · Cambios para el árbol familiar

Revisión del 15 de diciembre de 2026 · [Sitio en español](https://vassalloef.com/es/family/) · [Sitio en inglés](https://vassalloef.com/family/)

**3 fichas para modificar · 4 antepasados para agregar · 53 textos breves en español e inglés.**

Este documento contiene la lista de cambios, los textos en español y sus referencias. El archivo complementario `Silvia_Zampa.json` incluye ambas versiones de cada texto, valores anteriores y propuestos, vínculos y notas. Los dos describen las mismas operaciones. Usarlos una sola vez.

## 1. Cambios en las fichas existentes

| Ficha actual | Campo | Antes | Valor propuesto | Fuentes |
|---|---|---|---|---|
| Delfina Van de Voorde | Nacimiento | 1890 | **20 de julio de 1890** | [DE](#ref-de) |
| Delfina Van de Voorde | Lugar natal | Laguna Blanca, Chaco | **Empedrado, Corrientes, Argentina** 🇦🇷 | [M1](#ref-m1) [CE](#ref-ce) |
| Delfina Van de Voorde | Fallecimiento | 1950 | **20 de junio de 1981** | [DE](#ref-de) |
| Pedro Vandervorde | Nombre | Pedro Vandervorde | **Pedro Van de Voorde** | [M1](#ref-m1) [M3](#ref-m3) [EL](#ref-el) |
| Pedro Vandervorde | Nacimiento | Sin año | **c. 1855** | [CE](#ref-ce) [EL](#ref-el) |
| Pedro Vandervorde | Lugar natal | Italia | **Bélgica** 🇧🇪 | [CE](#ref-ce) [M1](#ref-m1) |
| María Matilde Domenero | Nombre | María Matilde Domenero | **María Matilde d’Haenens** (grafía provisional) | [EL](#ref-el) [M1](#ref-m1) |
| María Matilde Domenero | Nacimiento | Sin año | **c. 1857** | [CE](#ref-ce) [EL](#ref-el) |
| María Matilde Domenero | Lugar natal | Italia | **Bélgica** 🇧🇪 | [CE](#ref-ce) [M1](#ref-m1) |

La partida de defunción de Delfina consigna el nacimiento y la fecha de muerte. Su matrimonio especifica el pueblo natal. No se localizó su partida de nacimiento. Conservar vacías las defunciones de Pedro y María Matilde. Los años aproximados de ambos se deducen de sus edades en la documentación argentina.

## 2. Cuatro altas en la rama belga

Los cuatro nombres proceden del [acta de nacimiento de Elena](https://www.familysearch.org/ark:/61903/3:1:3QHV-J36C-39WD-8), hermana de Delfina. Pedro identificó a los padres de ambos cónyuges. **Para las cuatro altas dejar vacíos nacimiento, fallecimiento y lugar natal.**

| Persona nueva | Vínculo | Nota interna |
|---|---|---|
| **Juan Bautista Van de Voorde** | Padre de Pedro Van de Voorde | Nombre en castellano según el documento argentino. |
| **Virginia** | Madre de Pedro Van de Voorde | Solo el nombre. Posible lectura del apellido «Van Hesel» o «Van Hezel», pendiente. |
| **Bruno d’Haenens** | Padre de María Matilde d’Haenens | Misma grafía provisional que para su hija. |
| **Coleta** | Madre de María Matilde d’Haenens | Solo el nombre. La lectura «Bultine» no está confirmada. |

## 3. Criterios de implementación

- Aplicar solo a Silvia Zampa y sus antepasados directos. Las claves del documento son locales. Resolver cada ficha por nombre y vínculo con el hijo indicado. Conservar los identificadores y enlaces existentes, incluso si cambia el apellido.
- Modificar únicamente los campos de set. expected identifica el valor visible al revisar la web. Si ya coincide con el propuesto, no repetir la operación. Si aparece un tercer valor, conservarlo hasta cotejar la fuente. Un campo ausente se conserva en una ficha existente y queda vacío en una nueva.
- Usar fechas civiles sin conversión de zona horaria. Mostrar los años estimados con «c.» o «hacia». Si la interfaz solo admite fechas exactas, dejar el año estimado en una nota. No inventar el 1 de enero. Las banderas indican geografía actual. Los cambios de soberanía van en los textos.
- Para las altas, comprobar primero si ya hay un padre o una madre compatible. child_key señala a la persona de la que el registro es progenitor. El rol de parentesco no acredita un matrimonio. No deducir apellidos, países ni fechas por los datos de los hijos.
- Agregar cada fact una sola vez en su idioma. Las referencias y notas de edición son internas. No reemplazar textos que el agente ya haya incorporado. Conservar los matices de las inferencias y presentar el contexto del apellido como tal. No mostrar el contexto de homónimos como biografía.
- Los nombres de búsqueda son para cotejo interno. No crear personas nuevas por traducciones, errores de transcripción o variantes de un apellido. En particular, la forma antigua Domenero se conserva solo para identificar la ficha.

## 4. Textos breves por persona

Cada viñeta es un texto independiente. **Biografía** describe la persona. **Contexto** sitúa su lugar o apellido en una época. **Inferencia** identifica una conclusión al cruzar registros. Los rótulos y códigos de fuente pueden quedar fuera de la tarjeta. Las notas de edición nunca se muestran como hechos.

### Silvia Zampa

- **Inferencia** · Tres familias de las que desciende figuran en la nómina de 1878 de Resistencia. Allí aparecen como Zampa, Bravo y Chilisi. [WEB](#ref-web) [NO](#ref-no) [M1](#ref-m1) [CH](#ref-ch)
- **Biografía** · Su abuela paterna, Delfina, nació en Corrientes y era hija de dos inmigrantes belgas. [WEB](#ref-web) [CE](#ref-ce) [M1](#ref-m1)

### Francisco Teodoro Zampa

- **Biografía** · Su padre era un agricultor de Pagnacco y su madre, una costurera correntina de padres belgas. [WEB](#ref-web) [M1](#ref-m1)

### Delfina Van de Voorde

> **Edición** · Conservar el nombre y la bandera argentina. El día y mes de nacimiento proceden de la defunción, el lugar del matrimonio. No se localizó la partida natal. La muerte se inscribió el 22 de junio. El 20 es la fecha del fallecimiento.

- **Biografía** · A los cuatro años vivía en la zona rural de Empedrado con sus padres y su hermano Ireneo, los tres nacidos en Bélgica. [CE](#ref-ce)
- **Biografía** · Era costurera. Se casó con Santiago Zampa en Resistencia el 22 de febrero de 1908, a los 17 años. [M1](#ref-m1) [M2](#ref-m2)
- **Biografía** · El acta de casamiento conserva su firma junto a las de Santiago y su padre, Pedro. [M3](#ref-m3)
- **Biografía** · Murió en el Sanatorio Centenario de Resistencia, un mes antes de cumplir 91 años. [DE](#ref-de)

### Pedro Van de Voorde

> **Edición** · Año estimado por edad en el censo de 1895 y en el acta de Elena. Usar solo la bandera belga. La firma de 1908 apoya la grafía separada.

- **Biografía** · En 1895 trabajaba como agricultor en la zona rural de Empedrado, Corrientes. [CE](#ref-ce)
- **Biografía** · En 1908 dio su consentimiento para que su hija Delfina, de 17 años, se casara y firmó el acta con los novios. [M1](#ref-m1) [M2](#ref-m2) [M3](#ref-m3)
- **Biografía** · Al registrar a su hija Elena dejó por escrito los nombres de los cuatro abuelos de la niña. [EL](#ref-el)

### María Matilde d’Haenens

> **Edición** · Año estimado por edad en el censo de 1895 y en el acta de Elena. Usar solo la bandera belga. Grafía de trabajo tomada del acta de Elena. La forma legal belga y el uso de mayúsculas siguen pendientes. No publicar Domenero como apellido alternativo acreditado.

- **Biografía** · Su hijo Ireneo nació en Bélgica y su hija Delfina en Empedrado, Corrientes. [CE](#ref-ce) [M1](#ref-m1)
- **Biografía** · En 1895 declaró cuatro hijos y trece años de matrimonio con Pedro. [CE](#ref-ce)
- **Inferencia** · Si la familia viajó junta, habría emigrado entre el nacimiento de Ireneo en Bélgica, hacia 1883, y el de Delfina en Corrientes, en 1890. [CE](#ref-ce) [IR](#ref-ir) [ID](#ref-id) [DE](#ref-de) [M1](#ref-m1)

### Santiago Zampa

> **Edición** · Conservar 1873-08-01 y 1969-07-11. La fecha de muerte es la del árbol. El nombre italiano sirve para buscar registros. La crónica de 1967 le atribuye 93 años y el acta de 1908, 32. Del nacimiento se deducen 94 y 34 respectivamente.

- **Biografía** · En Pagnacco fue registrado como Giacomo Zampa. En su acta de casamiento argentina firmó Santiago Zampa. [GN](#ref-gn) [GI](#ref-gi) [M3](#ref-m3)
- **Inferencia** · Todo indica que José era su mellizo. Ambos figuran con los mismos padres y nacieron en Pagnacco el 1 de agosto de 1873. [GI](#ref-gi) [GP](#ref-gp) [NO](#ref-no)
- **Biografía** · Tenía cuatro años cuando llegó a Resistencia en 1878 con sus padres y sus hermanos Catalina y José. [GI](#ref-gi) [NO](#ref-no)
- **Biografía** · Quince años después de emigrar, él y José aún figuraban en las listas de reclutamiento de Udine de 1893. [GI](#ref-gi) [GP](#ref-gp) [NO](#ref-no)
- **Biografía** · En 1908 trabajaba como agricultor y se casó con Delfina Van de Voorde en Resistencia. [M1](#ref-m1)
- **Biografía** · En 1967 apenas recordaba el desembarco, pero sí cómo las primeras chozas de Resistencia dieron paso a casas y edificios. [F67](#ref-f67)
- **Biografía** · En su cumpleaños 94, en Colonia San Miguel, brindó por su salud y prometió asistir al 90.º aniversario de Resistencia. [F67](#ref-f67) [GI](#ref-gi)

### Antonio Zampa

> **Edición** · Mantener el lugar con la precisión actual. Pagnacco es el lugar de nacimiento de sus hijos. La nota de 1969 no es prueba de su defunción.

- **Contexto** · Cuando nació en 1835, la zona de Udine pertenecía al Reino Lombardo-Véneto, bajo dominio austríaco. [WEB](#ref-web) [UD](#ref-ud)
- **Biografía** · Llegó a Resistencia en 1878 con Dominga Franzolini y sus tres hijos, Catalina, Santiago y José. [NO](#ref-no)

### Doménica Franzolini

- **Contexto** · Nació en 1837, casi treinta años antes de que Udine se incorporara al Reino de Italia en 1866. [WEB](#ref-web) [UD](#ref-ud)
- **Biografía** · En los registros de sus hijos en Italia figura como Domenica y en los documentos argentinos como Dominga. [GI](#ref-gi) [GP](#ref-gp) [NO](#ref-no) [M1](#ref-m1)
- **Biografía** · Su madre, Anna, y su esposo, Antonio, compartían el apellido Zampa. [WEB](#ref-web) [DO](#ref-do)

### Anna Zampa

> **Edición** · Conservar su vínculo con Doménico Franzolini. Mantener separada de la Anna Zampa que aparece en la ficha militar de Luigi Bravo.

- **Contexto** · Nació en Pagnacco en octubre de 1806, el mismo año en que el Friul pasó al Reino de Italia de Napoleón. [AN](#ref-an) [UD](#ref-ud) [UN](#ref-un)
- **Contexto** · En su municipio, Pagnacco, el apellido Zampa ya aparece en una referencia a un testamento de 1468. [AN](#ref-an) [ZA](#ref-za)

### Doménico Franzolini

> **Edición** · Conservar el año estimado de 1804. El índice de defunción lo identifica por su esposa y sus padres.

- **Contexto** · En el transcurso de su vida, su Friul natal pasó del dominio austríaco al napoleónico, volvió a Austria y se incorporó a Italia. [WEB](#ref-web) [DO](#ref-do) [UN](#ref-un) [UD](#ref-ud)
- **Contexto** · Su pueblo natal, Zampis, se llama Çampis en friulano. Allí es especialmente frecuente el apellido de su esposa, Zampa. [WEB](#ref-web) [ZA](#ref-za)

### Bernardino Zampa

> **Edición** · No cambiar el nombre ni crear otro padre. El índice de Anna dice Bernardo y el de Marianna dice Bernardino. Verificar los originales antes de unificar las dos familias.

- **Biografía** · En el índice del nacimiento de su hija Anna, en 1806, su nombre figura como Bernardo. [AN](#ref-an)

### Doménica Bon

- **Contexto** · Hacia 1790, cuando se estima que nació, su pueblo de Plaino todavía pertenecía a la República de Venecia. [WEB](#ref-web) [UN](#ref-un) [UD](#ref-ud)

### Cecilia Josefina Bravo

- **Inferencia** · Sus abuelos paternos, Luis Bravo y María Chilese, aparecen de chicos en la misma nómina de colonos de 1878. [WEB](#ref-web) [NO](#ref-no) [CH](#ref-ch)

### José Bravo

- **Biografía** · Nació en El Palmar, Chaco. Sus padres, Luis Bravo y María Chilese, habían nacido en Italia. [WEB](#ref-web) [LB](#ref-lb) [CH](#ref-ch)

### Luis Bravo

> **Edición** · Conservar Fontanabona como dato del árbol. El registro militar corrobora Pagnacco. Mantener por ahora a Anna Peressutti, consignada en su defunción, y la duda en notas internas.

- **Contexto** · Nació en 1862 en Pagnacco, bajo dominio austríaco. Tenía cuatro años cuando la región se incorporó a Italia. [WEB](#ref-web) [LU](#ref-lu) [UD](#ref-ud)
- **Biografía** · Tenía 15 años cuando llegó a Resistencia. En la nómina de 1878 figura junto a sus hermanos Florencio y Lola. [NO](#ref-no) [LU](#ref-lu)
- **Inferencia** · Él y su futura esposa, María Chilese, figuran con sus respectivas familias en la misma lista de inmigrantes de 1878. [NO](#ref-no) [CH](#ref-ch) [LB](#ref-lb)

### Santiago Bravo

- **Biografía** · En la nómina de 1878 figura con Anita y tres hijos, Luis, Florencio y Lola. [NO](#ref-no) [LB](#ref-lb) [LU](#ref-lu)

### Anna Peressutti

> **Edición** · Conflicto de filiación pendiente. No presentar «Anita» como prueba independiente del apellido.

- **Biografía** · El acta de defunción de Luis Bravo, de 1924, la nombra como su madre. [LB](#ref-lb)

### María Chilese Peruzzi

> **Edición** · Conservar Chilese. Chilisi es una grafía de la nómina. No inferir Castelgomberto como lugar de nacimiento de María por ser el de su madre.

- **Inferencia** · En la nómina de 1878, su familia aparece como Chilisi. María figura con sus hermanos Catalina, Ángel, Moisés y Antonio. [NO](#ref-no) [CH](#ref-ch)
- **Biografía** · Se casó con Luis Bravo y lo sobrevivió por más de treinta años. [CH](#ref-ch) [LB](#ref-lb) [WEB](#ref-web)

### Giuseppe Chilese

- **Inferencia** · La nómina de 1878 lo identifica como José Chilisi y registra a Mónica y sus cinco hijos. [NO](#ref-no) [CH](#ref-ch)

### Mónica Peruzzi

- **Contexto** · En 1836, cuando nació, Castelgomberto pertenecía al Reino Lombardo-Véneto, gobernado por Austria. [WEB](#ref-web) [VI](#ref-vi)
- **Inferencia** · Aparece en la lista de 1878 junto a José y sus hijos Catalina, María, Ángel, Moisés y Antonio. [NO](#ref-no) [CH](#ref-ch)
- **Contexto** · En Castelgomberto, su pueblo natal, los Peruzzi aparecen ya en el censo de 1452. Diez personas compartían la misma casa. [WEB](#ref-web) [PE](#ref-pe)

### Pietro Peruzzi

- **Contexto** · Nació en Castelgomberto en 1811, cuando el Véneto formaba parte del Reino de Italia de Napoleón. [WEB](#ref-web) [VI](#ref-vi)
- **Contexto** · En 1444, un Peruzzi de su pueblo, Giampietro, representó a Castelgomberto ante el obispo de Vicenza por una cuestión de diezmos. [WEB](#ref-web) [PE](#ref-pe)

### Antonia Franceschi

- **Contexto** · Nació en 1816, un año después de que Austria creara el Reino Lombardo-Véneto, que incluía a Castelgomberto. [WEB](#ref-web) [VI](#ref-vi)

### Francesco Peruzzi

> **Edición** · Ambas notas son sobre homónimos de la localidad de su hijo. Si la interfaz no permite distinguir contexto de biografía, omitirlas. Conservar solo Italia para su nacimiento.

- **Contexto** · En 1609, un homónimo suyo fue uno de seis hombres detenidos en dos posadas por no embargar los bienes de un deudor en Castelgomberto. [WEB](#ref-web) [PE](#ref-pe)
- **Contexto** · Durante la peste de 1630, Castelgomberto nombró a un homónimo suyo, Francesco Peruzzi, entre sus tres responsables de sanidad. [WEB](#ref-web) [PE](#ref-pe)

### Julia Codutti

> **Edición** · El fact solo usa fechas del árbol. Verificar la coincidencia de día y mes antes de publicar si las fechas aún son provisionales.

- **Biografía** · Nació en Colonia Benítez el 12 de septiembre de 1899 y, según el árbol, murió el día de su cumpleaños número 74. [WEB](#ref-web)

### Luigi Codutti

> **Edición** · No enlazar con otro Luigi Codutti de la misma época sin confirmar padres o cónyuge.

- **Contexto** · Nació en Moruzzo hacia 1858, cuando el pueblo aún estaba bajo dominio austríaco. [WEB](#ref-web) [UD](#ref-ud)
- **Contexto** · En 2023 se presentó en su pueblo natal un libro sobre la historia de los Codutti en el Friul, escrito por Stefano N. Codutti. [WEB](#ref-web) [CO](#ref-co)

### Cecilia Pegoraro Degnani

- **Contexto** · Nació en Fagagna en 1873, siete años después de que la zona de Udine se incorporara al Reino de Italia. [WEB](#ref-web) [UD](#ref-ud)

### Fichas sin cambios

- **Rosa Fabris** · El índice de defunción de su hijo confirma su nombre. No precisar más su lugar de nacimiento. [DO](#ref-do)
- **Giuseppe Franzolini** · El índice de defunción de su hijo confirma su nombre. [DO](#ref-do)
- **Ángela Fin**
- **Luigi Pegoraro**
- **Rosa Del Do**

## 5. Dudas y exclusiones para el agente

- **Luis Bravo** · La defunción argentina dice Ana Peresutti y la lista italiana, Anna Zampa. Mantener a Anna Peressutti como figura en el árbol, con aviso interno. Buscar el bautismo del 12 de abril de 1862 en la parroquia correspondiente a Fontanabona o en el duplicado diocesano. Tobia Bravo es una pista, no un hermano confirmado. [LB](#ref-lb) [LU](#ref-lu) [TB](#ref-tb) [UA](#ref-ua)
- **Santiago Zampa** · No atribuirle la foto contigua a la crónica de 1967, un idioma habitual, asistencia efectiva en 1968 ni el título de último sobreviviente. El artículo de 1969 nombra a Antonio y la edad tampoco encaja. La lista militar no demuestra servicio, regreso a Italia ni evasión. [F67](#ref-f67) [F69](#ref-f69) [GI](#ref-gi) [GP](#ref-gp)
- **Matrimonio de Pedro y María Matilde** · Hacia 1882 es una estimación a partir de trece años de casados en 1895. No se documentó el lugar ni el día. La localidad de nacimiento de Ireneo parece decir Drongen, pero no asignarla a sus padres. No consta un barco ni una fecha de viaje. [CE](#ref-ce) [IR](#ref-ir) [ID](#ref-id)
- **Hermanos fuera de la línea directa** · Mencionar a Giuseppe/José y Catalina como hermanos de Santiago, y a Ireneo y Elena como hermanos de Delfina. No sumarlos como antepasados. No completar fechas para Elena por aproximación. [NO](#ref-no) [GI](#ref-gi) [GP](#ref-gp) [CE](#ref-ce) [IR](#ref-ir) [EL](#ref-el)
- **Zampa y Franzolini** · No convertir a Pietro Zampa, citado en 1468, en ancestro comprobado. Tampoco inferir parentesco entre Antonio y su suegra Anna por compartir apellido. No conectar a Bernardino con otros hijos a partir de un índice sin examinar las partidas. [ZA](#ref-za) [AN](#ref-an) [MA](#ref-ma) [DO](#ref-do)
- **Peruzzi y Codutti** · La referencia del siglo XV y las historias de 1609 y 1630 describen a vecinos de Castelgomberto. No se probó que fueran antepasados, ni que los dos Francesco históricos fueran la misma persona. No añadir siglos al linaje Codutti por el libro de Moruzzo. [PE](#ref-pe) [CO](#ref-co)
- **Llegada a Resistencia** · La nómina transcrita está encabezada con el 27 de enero de 1878. La conmemoración del 2 de febrero es otro dato. Mostrar solo 1878 en los relatos de llegada. No afirmar que viajaron en un mismo barco, que se conocieron en viaje o que fundaron la provincia. [NO](#ref-no) [F67](#ref-f67)
- **Julia Codutti y las fechas heredadas** · La coincidencia de cumpleaños y muerte de Julia se calcula con los datos existentes. Si las fechas son tentativas, omitir el texto hasta confirmar. Los datos del árbol que se conservan no fueron todos verificados de nuevo con actas. [WEB](#ref-web)

## 6. Verificación final

- [ ] Comprobar Delfina en ambas versiones. Debe mostrar 1890–1981, los días 20 de julio y 20 de junio al desplegar las fechas y Empedrado en el lugar natal. No debe quedar otra Delfina en Laguna Blanca.
- [ ] El padre y la madre de Delfina deben conservar sus vínculos y tener bandera belga. Sus cuatro abuelos deben quedar en las parejas de progenitores correctas. No dar banderas a los cuatro por inferencia.
- [ ] Partiendo de los 94 antepasados que mostraba la página, si se agregan las cuatro fichas y nada más cambia, el total será 98. Recalcular a partir de los datos. No fijar el número en el código.
- [ ] Verificar el filtro materno y los textos en ES y EN. No mezclar Santiago Bravo con Santiago Zampa, ni Anna Peressutti con Anna Zampa. Una segunda aplicación no debe duplicar fichas, fuentes ni facts.

## 7. Fuentes trazables

Los enlaces de FamilySearch pueden requerir iniciar sesión. Los índices italianos, la nómina transcrita, la prensa y las actas manuscritas tienen distinto valor probatorio. Las fuentes históricas respaldan el contexto geográfico, mientras que WEB identifica lo que ya decía el árbol.

<a id="ref-web"></a>**WEB** · [Árbol de Fabrizio Vassallo. Base para nombres, vínculos y fechas que se conservan](https://vassalloef.com/family/)

<a id="ref-webes"></a>**WEBES** · [Árbol en español](https://vassalloef.com/es/family/)

<a id="ref-m1"></a>**M1** · [Registro Civil de Resistencia, 22 de febrero de 1908. Matrimonio Zampa–Van de Voorde, datos de los contrayentes, padres y consentimiento](https://www.familysearch.org/ark:/61903/3:1:3QHV-P3J3-X9ZF-F)

<a id="ref-m2"></a>**M2** · [Matrimonio, segunda página. Continuación del consentimiento y ceremonia](https://www.familysearch.org/ark:/61903/3:1:3QHV-P3J3-X9ZP-B)

<a id="ref-m3"></a>**M3** · [Matrimonio, tercera página. Firmas de Santiago, Delfina y Pedro, antes del acta 8](https://www.familysearch.org/ark:/61903/3:1:3QHV-P3J3-X9Z3-N)

<a id="ref-ce"></a>**CE** · [Segundo Censo Nacional, 1895. Empedrado, primera sección rural, renglones 6–10](https://www.familysearch.org/ark:/61903/3:1:S3HY-66TJ-P)

<a id="ref-de"></a>**DE** · [Defunción de Delfina Vandevoorde de Zampa, Resistencia, junio de 1981. Diferenciar fecha de muerte e inscripción](https://www.familysearch.org/ark:/61903/3:1:3QHV-J3DX-93SP)

<a id="ref-el"></a>**EL** · [Nacimiento de Elena, hermana de Delfina. Pedro declara la filiación de ambos padres y los nombres de los cuatro abuelos](https://www.familysearch.org/ark:/61903/3:1:3QHV-J36C-39WD-8)

<a id="ref-ir"></a>**IR** · [Matrimonio de Ireneo Van de Voorde, Makallé, 15 de mayo de 1943](https://www.familysearch.org/ark:/61903/3:1:3QHV-23XQ-S2DS)

<a id="ref-id"></a>**ID** · [Defunción de Ireneo Van de Voorde, 1958](https://www.familysearch.org/ark:/61903/3:1:3QHV-V3XQ-SBY2)

<a id="ref-gi"></a>**GI** · [Archivio di Stato di Udine, Friuli in prin. Giacomo Zampa, lista de 1893, volumen 228, n.º 614](https://friulinprin.cultura.gov.it/act/144883)

<a id="ref-gp"></a>**GP** · [Misma serie. Giuseppe Zampa, n.º 688](https://friulinprin.cultura.gov.it/act/144946)

<a id="ref-gn"></a>**GN** · [Índice de nacimientos de Udine, Giacomo Zampa, 1873](https://www.familysearch.org/ark:/61903/1:1:CJPW-7KN2)

<a id="ref-no"></a>**NO** · [Nómina publicada del primer contingente de agricultores italianos de 1878. Buscar ZAMPA, BRAVO y CHILISI](https://www.famiglietrentine.org/la-llegada-de-los-inmigrantes-italianos-al-chaco-argentina/)

<a id="ref-f67"></a>**F67** · [Friuli nel Mondo, noviembre de 1967, p. 7, «Un pioniere di Resistencia», columna izquierda](https://www.friulinelmondo.com/wp-content/uploads/assets/files/anni_60/168-11-1967.pdf#page=7)

<a id="ref-f69"></a>**F69** · [Friuli nel Mondo, julio de 1969, p. 9, «L’ultimo pioniere di Resistencia». Identidad discutida](https://www.friulinelmondo.com/wp-content/uploads/assets/files/anni_60/185-07-1969.pdf#page=9)

<a id="ref-an"></a>**AN** · [Índice del registro civil de Udine. Nacimiento de Anna Zampa, 1806](https://www.familysearch.org/ark:/61903/1:1:QGRV-VY7C)

<a id="ref-ma"></a>**MA** · [Índice de Udine. Marianna Zampa, hija de Bernardino Zampa y Domenica Bon. Comparación de nombres](https://www.familysearch.org/ark:/61903/1:1:QGRV-Z7YH)

<a id="ref-do"></a>**DO** · [Índice del registro civil de Udine. Defunción de Domenico Franzolini, 1888](https://www.familysearch.org/ark:/61903/1:1:QGRV-78GL)

<a id="ref-za"></a>**ZA** · [La Patrie dal Friûl, noviembre de 2016, p. 3, entrada ZAMPA. Referencia al testamento de 1468](https://arlef.it/app/uploads/stampa-friulana/patrie.novembar-2016_cerce.pdf#page=3)

<a id="ref-lu"></a>**LU** · [Friuli in prin. Luigi Bravo, Pagnacco, 12 de abril de 1862, lista de 1882, n.º 248](https://friulinprin.cultura.gov.it/act/135478)

<a id="ref-lb"></a>**LB** · [Registro Civil del Chaco. Defunción de Luis Bravo, septiembre de 1924](https://www.familysearch.org/ark:/61903/3:1:3QHV-N3ZL-H9JH-G)

<a id="ref-tb"></a>**TB** · [Friuli in prin. Tobia Bravo, 1869. Pista para cotejo, sin vínculo probado con Luis](https://friulinprin.cultura.gov.it/person/207178)

<a id="ref-ch"></a>**CH** · [Registro Civil del Chaco. Defunción de María Chilese, 1955. Esposo y padres](https://www.familysearch.org/ark:/61903/3:1:3QHV-V36C-Q9GK-L)

<a id="ref-ud"></a>**UD** · [Archivio di Stato di Udine, inventario de la anagrafe de Udine. Cronología de 1806 a 1866](https://archiviodistatoudine.cultura.gov.it/fileadmin/risorse/img_patrimonio/inventari/comune_udine_anagrafe_inventario.pdf#page=1)

<a id="ref-un"></a>**UN** · [Archivio di Stato di Udine, archivo municipal napoleónico, cronología inicial](https://archiviodistatoudine.cultura.gov.it/fileadmin/risorse/img_patrimonio/inventari/comune_udine_pn_inventario.pdf#page=6)

<a id="ref-ua"></a>**UA** · [Archivio di Stato di Udine. Registros parroquiales austríacos y duplicados diocesanos](https://archiviodistatoudine.cultura.gov.it/home/friuli-in-prin/ricerca-dei-documenti-anagrafici)

<a id="ref-vi"></a>**VI** · [Archivio di Stato di Vicenza. Fondos napoleónicos y austríacos de Vicenza](https://archiviodistatovicenza.cultura.gov.it/patrimonio/archivi/)

<a id="ref-pe"></a>**PE** · [Silvano Fornasa, «L’uomo, la terra e l’anima», Castelgomberto, 1999, pp. 111–369. Buscar «de Peruciis», «350 ducati» y «deputati alla sanità»](https://www.academia.edu/36777974/L_uomo_la_terra_e_l_anima_Storia_di_famiglie_vita_economica_e_dimensione_religiosa_a_Castelgomberto_in_et%C3%A0_Moderna_in_Castelgomberto_Storia_di_una_comunit%C3%A0_rurale_dal_Medioevo_all_Ottocento_a_cura_di_Silvano_Fornasa_e_Sergio_Zamperetti_Vicenza_1999_pp_111_369)

<a id="ref-co"></a>**CO** · [Moruzzo, 17 de febrero de 2023. Presentación del libro de Stefano N. Codutti, I Codutti, antica famiglia del Friuli](https://www.vivimoruzzo.it/it/attivita-culturali-iniziative-varie-e-altro/archivio-eventi/dettaglio-news/article/presentazione-del-volume-i-codutti/)
