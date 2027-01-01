=== privacy
# Política de privacidad de Kati

**Fecha de entrada en vigor:** {DATE}
**App:** Kati AI Photo Editor (Android, paquete `com.kati.photo`)
**Proveedor:** Nakarin Kachatan (Lingora Lab), Tailandia ("nosotros")
**Contacto:** {EMAIL}

Kati es un editor de fotos. La mayoría de las funciones se ejecutan por completo en tu teléfono. Esta política explica qué sale de tu teléfono, por qué y cómo puedes borrarlo.

## 1. Resumen
- **Edición en el dispositivo:** la edición, las herramientas de belleza, los looks de rostro, el ajuste de cuerpo, el borrado de fondo, las fotos de documento, los filtros y los collages se ejecutan en tu teléfono. Estas fotos **no se envían a nuestro servidor**.
- **Foto de perfil con IA:** solo cuando usas **Foto de perfil con IA**, la foto que eliges se envía a nuestro servidor y a nuestro proveedor de IA (OpenAI, o fal como respaldo cuando OpenAI no está disponible o está saturado) para crear el resultado. Se borra después del procesamiento.
- **Sin cuenta:** no pedimos tu nombre, correo ni número de teléfono. La app usa un ID anónimo creado al instalarla.
- **Pagos:** Google Play gestiona todos los pagos. Nunca vemos los datos de tu tarjeta.
- **Estadísticas de uso:** conteos anónimos de qué herramientas se usan, para mejorar la app. Puedes desactivarlas en Configuración.
- **Informes de fallos:** si la app se cierra inesperadamente, un informe técnico sin fotos ni datos personales nos ayuda a corregirlo. Usa el mismo interruptor que las estadísticas de uso.
- **Elimina cuando quieras:** en **Yo → Configuración → Eliminar mis datos**.

## 2. Acceso a fotos y permisos
- Kati usa el selector de fotos de Android. La app ve **solo las fotos que eliges**, no toda tu galería.
- **Cámara:** se usa solo cuando abres la cámara dentro de Kati.
- **Guardado:** las fotos guardadas van a `Pictures/Kati` y los PDF de fotos de documento a `Documents/Kati`.
- Kati no pide permiso para leer todas tus fotos o archivos.
- **Copia de seguridad de Android:** en la versión actual (0.1.0), las fotos guardadas dentro de la app (las copias pequeñas de "antes", las fotos tomadas con la cámara de Kati y las máscaras de recorte) pueden incluirse en la copia de seguridad de Android en **tu propio Google Drive**, si la tienes activada en tu teléfono. No se envían a nuestro servidor. La próxima versión las excluirá. Puedes desactivar la copia de seguridad en los ajustes de tu teléfono.

## 3. Datos que procesamos
### 3.1 Fotos usadas para Foto de perfil con IA
- **Qué enviamos:** la única foto que eliges para un estilo de la Foto de perfil con IA.
- **A dónde va:** a nuestro servidor en Google Cloud en Bangkok, Tailandia, y luego a OpenAI (nuestro proveedor principal de imágenes con IA) para crear el resultado. Cuando OpenAI no está disponible o está saturado, la misma foto se envía a fal (fal.ai, nuestro proveedor de respaldo, que usa el modelo de imágenes FLUX).
- **Cuánto tiempo la guardamos:** borramos la foto y el resultado de nuestro servidor justo después del procesamiento. No usamos tus fotos para entrenar modelos. OpenAI procesa la imagen según su política de datos de API y puede conservar datos de API por un tiempo limitado para detectar abusos antes de borrarlos. Cuando se usa fal, le pedimos que no guarde la solicitud y que borre el archivo del resultado en 10 minutos; fal procesa la imagen según su [política de privacidad](https://fal.ai/privacy) y puede conservar algunos registros del servicio.
- **Reportar un resultado:** si tocas "Reportar este resultado", solo recibimos el estilo, el motivo que elegiste y el número de solicitud. Nunca la foto.
- **Base legal (EEE/Reino Unido):** prestar el servicio que pediste.

### 3.2 ID anónimo de la app y fotos con IA
- Usamos Firebase Anonymous Authentication para crear un ID aleatorio para tu instalación.
- Nuestro servidor guarda este ID junto con tus fotos con IA restantes y tu historial de la Foto de perfil con IA (nombres de estilo y fechas, no fotos).
- Así tus fotos con IA se conservan al reiniciar la app. No está vinculado a tu nombre ni a tu cuenta de Google.

### 3.3 Compras (Kati Premium)
- Google Play procesa las compras.
- Para darte las fotos con IA de Premium, nuestro servidor recibe de la app el token de compra y el ID del producto, y los verifica con Google Play.
- Guardamos el estado de la suscripción, el plan y la fecha de renovación con tu ID anónimo.
- No recibimos tus datos de pago.
- **Paquetes de fotos con IA:** compras únicas a través de Google Play (no son una suscripción y no se renuevan automáticamente). Nuestro servidor recibe el token de compra y el ID del producto, los verifica con Google Play y agrega las fotos a tu ID anónimo. Las fotos del paquete no vencen. Para que puedas restaurar los paquetes después de borrar la app o cambiar de teléfono, nuestro servidor también guarda el número de pedido de Google Play de cada paquete con tu ID anónimo.

### 3.4 Integridad de la app y ajustes
- **Integridad de la app:** usamos Firebase App Check para confirmar que las solicitudes vienen de la app genuina. Esto ayuda a evitar el abuso de las fotos con IA.
- **Configuración remotos:** usamos Firebase Remote Config para activar o desactivar funciones. Esto descarga ajustes a tu teléfono y no sube tus datos personales.
- **Registros del servidor:** cuando la app se conecta a nuestro servidor, el registro guarda la dirección IP, la hora y datos técnicos de la solicitud. Se conservan 30 días como máximo y luego se borran automáticamente. Nunca contienen fotos.

### 3.5 Registros contra abusos
- Para evitar el abuso de la Foto de perfil con IA y las restauraciones de paquetes o los reembolsos repetidos, nuestro servidor guarda un contador mínimo vinculado a tu ID anónimo y a las comprobaciones de integridad del dispositivo.
- Este contador se conserva incluso después de usar "Eliminar mis datos". Sin él, alguien podría reiniciar la app una y otra vez para saltarse estos límites.
- El contador no contiene fotos ni datos personales.

### 3.6 Estadísticas de uso (Firebase Analytics)
- **Qué recopilamos:** eventos anónimos como abrir la app, abrir o aplicar una herramienta (solo su nombre), guardar (la cantidad de herramientas usadas), abrir la página Premium o la hoja de paquetes (desde qué pantalla) y una compra completada.
- **Compras:** cuando se completa una compra, Google Analytics registra automáticamente el ID del producto, su nombre, el precio, la moneda y la cantidad, y si es una suscripción, una prueba gratuita o un precio de lanzamiento. No recibe los datos de tu tarjeta ni de pago.
- **Nunca se recopila:** tus fotos, el texto que escribes, nombres de archivos ni tu ubicación GPS. Sin ID de publicidad, sin Google Signals y sin un ID de usuario vinculado a ti.
- **Ubicación aproximada:** no recopilamos tu ubicación GPS. Google Analytics estima tu país y ciudad aproximados a partir de tu dirección IP. Se detiene al desactivar el interruptor de estadísticas de abajo.
- **Por qué:** para saber qué herramientas usa la gente y dónde se puede mejorar la app. Base legal (EEE/Reino Unido): tu consentimiento. En otros lugares: nuestro interés legítimo en mejorar la app.
- **EEE, Reino Unido y Suiza:** no se recopila nada a menos que aceptes en el formulario de consentimiento de Google.
- **Desactivar:** **Yo → Configuración → Enviar estadísticas de uso anónimas**. El envío se detiene al instante. "Eliminar mis datos" también restablece el ID de estadísticas.
- **Conservación:** 2 meses en Google Analytics y luego se eliminan.

### 3.7 Informes de fallos (Firebase Crashlytics)
- **Qué recopilamos:** cuando la app se cierra inesperadamente o una herramienta falla: el modelo del teléfono, la versión de Android, la versión de la app, el lugar del código de la app donde ocurrió el problema y solo estos detalles: la herramienta abierta, el tamaño de la foto en píxeles (por ejemplo, 4000×3000), la memoria total del teléfono y si se usó la GPU o la CPU. Crashlytics también agrega un ID de instalación aleatorio que no está vinculado a tu nombre ni a tu cuenta.
- **Nunca se recopila:** tus fotos, el texto que escribes, nombres ni rutas de archivos ni tu ubicación. Sin ID de usuario.
- **Por qué:** para encontrar y corregir los fallos. Base legal (EEE/Reino Unido): tu consentimiento. En otros lugares: nuestro interés legítimo en que la app funcione bien.
- **El mismo interruptor que las estadísticas de uso:** desactivar **Enviar estadísticas de uso anónimas** también detiene los informes de fallos y borra los que aún no se enviaron. En el EEE, Reino Unido y Suiza no se envía nada a menos que aceptes en el formulario de consentimiento de Google.
- **Conservación:** 90 días en Firebase Crashlytics y luego se eliminan.

## 4. Lo que no hacemos
- No vendemos tus datos personales.
- No subimos tu galería ni ninguna foto que no hayas elegido para Foto de perfil con IA.
- No usamos tus fotos para entrenar modelos de IA.
- No usamos datos faciales para identificarte. Los puntos del rostro que usan las herramientas de belleza se calculan en tu teléfono y no se guardan ni se envían.
- No usamos IDs de publicidad y Kati no muestra anuncios.

## 5. Compartir datos
- **Proveedores de servicios** que ayudan a operar la app: Google (Firebase, Cloud Run, Google Play), OpenAI (creación de imágenes de la Foto de perfil con IA) y fal (creación de imágenes con IA de respaldo, cuando OpenAI no está disponible o está saturado).
- **Informes de fallos:** los procesa para nosotros Google (Firebase Crashlytics).
- **Motivos legales:** podemos compartir datos si la ley lo exige.
- **Lo que tú decides compartir:** cuando compartes una foto o un clip de antes/después en otra app, como TikTok, Instagram, Facebook o X, se aplica la política de privacidad de esa app.

## 6. Transferencias internacionales
- Nuestro servidor está en Tailandia. Google, OpenAI y fal pueden procesar datos en otros países, incluido Estados Unidos.
- Cuando se requiere, estas transferencias están protegidas por las cláusulas contractuales tipo de los proveedores.

## 7. Conservación
| Datos | Cuánto tiempo los guardamos |
|---|---|
| Foto y resultado de la Foto de perfil con IA | Se borran justo después del procesamiento en nuestro servidor |
| Historial de la Foto de perfil con IA | Hasta que lo borres o uses "Eliminar mis datos" |
| Fotos con IA de Premium y estado de la suscripción | Se conservan hasta que nos pidas borrarlos; aún no hay borrado automático. Las fotos con IA de Premium vuelven al restaurar tu compra |
| Paquetes de fotos con IA: fotos restantes y números de pedido de Google Play | Se conservan para que puedas restaurarlos, hasta que nos pidas borrarlos; aún no hay borrado automático |
| Reportes de resultados (estilo, motivo, número de solicitud) | Se conserva hasta que nos pidas borrarlo; aún no hay borrado automático |
| Contador contra abusos | Se conserva hasta que nos pidas borrarlo; aún no hay borrado automático |
| Registros del servidor (con dirección IP) | 30 días como máximo; luego se borran automáticamente |
| Estadísticas de uso | 2 meses (Google Analytics) y luego se eliminan |
| Informes de fallos | 90 días (Firebase Crashlytics) y luego se eliminan |
| Datos en tu teléfono | Hasta que los borres o desinstales la app |

## 8. Tus opciones y derechos
- **Borrar:** en la app, ve a **Yo → Configuración → Eliminar mis datos**. Esto elimina favoritos, ajustes e historial de la Foto de perfil con IA en tu teléfono y en nuestro servidor, y restablece el ID de estadísticas. Se conservan tus fotos guardadas, tu suscripción Premium, tus fotos con IA restantes y los números de pedido de tus paquetes. Consulta [Cómo borrar tus datos](delete.html).
- **Estadísticas de uso:** desactívalas en **Yo → Configuración → Enviar estadísticas de uso anónimas**.
- **Informes de fallos:** se desactivan con el mismo interruptor. "Eliminar mis datos" también borra los informes de fallos que aún no se enviaron.
- **Desinstalar:** al desinstalar la app se eliminan todos sus datos de tu teléfono.
- **Tus derechos:** según dónde vivas (por ejemplo, el RGPD en el EEE/Reino Unido, la LFPDPPP en México o la LGPD en Brasil), puedes tener derecho a acceder, rectificar, borrar, oponerte o limitar el tratamiento de tus datos, y a presentar una queja ante tu autoridad de protección de datos.
- Para ejercer estos derechos, escribe a {EMAIL} con el asunto "Kati privacy".

## 9. Menores
- Kati no está dirigida a menores de 13 años, o de la edad mínima de tu país.
- No recopilamos datos de menores a sabiendas. Si crees que un menor usó Foto de perfil con IA, contáctanos y borraremos los datos relacionados.

## 10. Seguridad
- **En tránsito:** los datos se cifran con HTTPS.
- **En el servidor:** el acceso es limitado y las claves se guardan en Google Secret Manager.
- Ningún método es 100 % seguro, pero mantenemos al mínimo los datos que conservamos.

## 11. Cambios
Si cambiamos esta política, actualizaremos la fecha de entrada en vigor y, si el cambio es importante, te avisaremos en la app.

## 12. Contacto
Nakarin Kachatan (Lingora Lab) · Tailandia · {EMAIL}

=== terms
# Términos de uso de Kati

**Fecha de entrada en vigor:** {DATE}
**Proveedor:** Nakarin Kachatan (Lingora Lab), Tailandia ("nosotros")
**Contacto:** {EMAIL}

Al descargar o usar Kati ("la app"), aceptas estos Términos. Si no estás de acuerdo, no uses la app. Nuestra [Política de privacidad](privacy.html) explica cómo tratamos los datos.

## 1. Quién puede usar Kati
- Debes tener al menos 13 años, o la edad mínima de tu país.
- Si tienes menos de 18 años, necesitas permiso de tu madre, padre o tutor para comprar Kati Premium.

## 2. Tus fotos
- **Sigues siendo el dueño.** Eres dueño de las fotos que editas y de los resultados que creas.
- **Qué podemos hacer con ellas:** usamos tus fotos solo para ofrecer las funciones que pides. La mayor parte de la edición ocurre en tu teléfono.
- **Foto de perfil con IA:** al usar Foto de perfil con IA, nos das a nosotros y a nuestros proveedores de IA un permiso limitado para procesar la foto que elijas, solo para crear tu resultado. Después la borramos, como se describe en la Política de privacidad.
- **Tu responsabilidad:** debes tener derecho a usar cada foto que editas, incluido el consentimiento de las personas que aparecen en ella.

## 3. Uso aceptable
Aceptas no usar Kati para:
- editar o compartir fotos de otras personas de forma que las acose, humille o engañe, o sin su permiso cuando se requiere consentimiento;
- crear contenido sexual que involucre a menores de 18 años, o contenido sexual de una persona real sin su consentimiento;
- suplantar a alguien, crear documentos de identidad falsos o cometer fraude. Las herramientas de foto de documento son solo para hacer tus propias fotos auténticas para trámites oficiales;
- infringir la ley o los derechos de autor, marcas o privacidad de cualquier persona;
- hacer ingeniería inversa, copiar o revender la app, abusar de las fotos con IA o intentar saltarse las compras o los controles de seguridad.

Podemos suspender las funciones de IA de una instalación que incumpla estas reglas. Puedes reportar un resultado de IA con "Reportar este resultado".

## 4. Imágenes editadas y resultados de IA
- Las herramientas de belleza, forma del rostro, ajuste de cuerpo e IA cambian el aspecto de las personas. Los resultados son ediciones creativas, no una imagen fiel de la realidad. Piensa bien cómo los compartes.
- Los resultados de IA se crean automáticamente y pueden tener errores. No garantizamos ningún resultado concreto.
- **Fotos de documento:** seguimos las reglas de tamaño publicadas, pero cada autoridad decide qué acepta. Revisa los requisitos vigentes de la oficina donde haces el trámite. No somos responsables si una foto es rechazada.

## 5. Kati Premium y fotos con IA
- **Suscripciones:** Kati Premium se vende a través de Google Play como suscripción con renovación automática (semanal, mensual o anual). El precio aparece en la app y en Google Play antes de comprar.
- **Cobro:** Google Play cobra a tu cuenta al confirmar la compra y al inicio de cada periodo de renovación, salvo que canceles al menos 24 horas antes de que termine el periodo.
- **Cancelar:** puedes cancelar cuando quieras en Google Play → Pagos y suscripciones. Conservas Premium hasta el final del periodo pagado.
- **Reembolsos:** se gestionan según la política de reembolsos de Google Play. No podemos emitir reembolsos directamente.
- **Pruebas gratis:** si se ofrece una prueba gratis, se convierte en suscripción de pago al terminar, salvo que canceles antes.
- **Fotos con IA y pruebas gratuitas:** una prueba gratuita no incluye fotos con IA. Empiezan con el primer período pagado.
- **Fotos con IA:** Premium da fotos con IA por cada periodo de facturación (mensual o semanal) según se muestra en la app. Las fotos con IA de Premium no usadas no se acumulan para el siguiente periodo. Las fotos con IA no tienen valor en dinero y no se pueden transferir a otra persona ni vender. Las fotos con IA de Premium vuelven en una nueva instalación al restaurar tu compra.
- **Paquetes de fotos con IA:** los paquetes son compras únicas a través de Google Play, no suscripciones, y no se renuevan. Google Play muestra el precio antes de comprar. Las fotos del paquete no vencen, no tienen valor en dinero y no se pueden transferir a otra persona. Si borras la app o cambias de teléfono, puedes restaurar las fotos restantes del paquete con el número de pedido de Google Play en **Yo → Configuración → Restaurar paquetes de fotos con IA**. Los paquetes a precio de miembro son solo para miembros Premium: si se compra uno sin Premium, no da fotos y se reembolsa a través de Google Play. Un pago pendiente da las fotos cuando Google Play lo confirma.
- **Cambios:** podemos cambiar las funciones o precios de Premium en el futuro. Los cambios de precio seguirán las reglas de aviso a suscriptores de Google Play.

## 6. Versión gratis
- La versión gratis puede añadir un logo de Kati a las fotos guardadas.
- Algunas herramientas te dejan probar funciones Premium antes de guardar. Para guardarlas necesitas Premium.

## 7. Nuestra app
- Kati, su diseño, logotipo y mascota (Mochi) nos pertenecen.
- Te otorgamos una licencia personal, no exclusiva e intransferible para usar la app con fines personales no comerciales, además del uso comercial de tus propias fotos editadas, como fotos de productos para tu tienda.
- Kati incluye componentes de código abierto con sus propias licencias, listadas en Configuración → Licencias de código abierto.

## 8. Servicios de terceros
- Kati usa servicios de Google (Google Play, Firebase), OpenAI y fal.
- Cuando compartes en apps como TikTok, Instagram, Facebook o X, se aplican sus términos. No somos responsables de esos servicios.

## 9. Exención de garantías
Kati se ofrece "tal cual" y "según disponibilidad". En la medida que lo permita la ley, no garantizamos que la app esté libre de errores, siempre disponible o sea adecuada para un fin concreto.

## 10. Limitación de responsabilidad
- En la medida que lo permita la ley, no somos responsables de pérdidas indirectas o consecuentes, ni de la pérdida de datos o fotos. Guarda copias de las fotos que te importan.
- Nuestra responsabilidad total ante ti se limita a lo que pagaste por Kati Premium y paquetes de fotos con IA en los 12 meses anteriores al reclamo.
- Nada en estos Términos limita los derechos que te otorgan las leyes de protección al consumidor que no se pueden renunciar.

## 11. Dejar de usar la app
- Puedes dejar de usar Kati en cualquier momento desinstalándola. Recuerda cancelar también la suscripción en Google Play.
- Podemos dejar de ofrecer la app o algunas funciones. Si dejamos de ofrecer una función de pago, intentaremos avisar con antelación razonable.

## 12. Cambios en estos Términos
- Podemos actualizar estos Términos. Cambiaremos la fecha de entrada en vigor y, si el cambio es importante, te avisaremos en la app.
- Si sigues usando Kati después de que los cambios entren en vigor, aceptas los nuevos Términos.

## 13. Ley aplicable
- Estos Términos se rigen por las leyes de Tailandia.
- Si eres consumidor y vives en otro país, conservas la protección de tu ley local.

## 14. Contacto
Nakarin Kachatan (Lingora Lab) · Tailandia · {EMAIL}

=== delete
# Cómo borrar tus datos de Kati

**App:** Kati AI Photo Editor (paquete `com.kati.photo`) · **Proveedor:** Nakarin Kachatan (Lingora Lab)

## Borrar en la app
1. Abre Kati y toca **Yo** en la parte inferior.
2. Toca **Configuración** (el engranaje).
3. Desplázate hacia abajo y toca **Eliminar mis datos**.
4. Lee la lista y toca **Eliminar datos**. Necesitas conexión a internet.

## Qué se borra
- Favoritos (filtros, looks, recetas) y todos los ajustes de tu teléfono.
- Tu historial de la Foto de perfil con IA, en tu teléfono y en nuestro servidor.
- El ID anónimo de estadísticas de uso (se crea uno nuevo).
- Los informes de fallos en tu teléfono que aún no se enviaron.

## Qué se conserva
- Las fotos que guardaste en tu teléfono (bórralas desde la galería).
- Tu suscripción Premium (adminístrala o cancélala en Google Play → Pagos y suscripciones).
- Tus fotos con IA restantes, tus paquetes de fotos con IA y sus números de pedido de Google Play (para poder restaurarlos), y un contador mínimo contra abusos sin fotos ni datos personales (se conserva hasta que nos pidas borrarlo; aún no hay borrado automático).
- Registros del servidor con tu dirección IP (se borran automáticamente en un plazo de 30 días).
- En la versión actual (0.1.0), una copia de las fotos guardadas dentro de la app que Android puede haber respaldado en tu propio Google Drive. Puedes borrarla en los ajustes de copias de seguridad de Google Drive.

Las fotos de la Foto de perfil con IA nunca se guardan: se borran de nuestro servidor justo después de crear la imagen.

## Sin la app
Si ya no tienes la app, escribe a **{EMAIL}** con el asunto "Kati delete my data". Respondemos en un plazo de 30 días. Al desinstalar la app se eliminan todos sus datos de tu teléfono.

[Política de privacidad](privacy.html) · [Términos de uso](terms.html)
