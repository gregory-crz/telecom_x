# 📊 Informe Final: Análisis de Fuga de Clientes (Churn)

## 1. ¿Cuál era el problema?

**Telecom X** estaba perdiendo muchos clientes. Mi misión como estudiante de análisis de datos fue descubrir **por qué se van** y proponer soluciones usando Python.

---

## 2. ¿Qué hice con los datos? (Limpieza)

Recibí datos "sucios" y desordenados desde la API. Hice lo siguiente para arreglarlos:

1.  **Aplané los datos:** Venían en cajas dentro de cajas (JSON anidado) y los saqué para tener una tabla ordenada.
2.  **Arreglé errores:** La columna de pagos tenía espacios vacíos que convertí a números reales.
3.  **Traduje todo:** Pasé los nombres de columnas a español para que sea fácil de entender.
4.  **Creé datos nuevos:** Calculé cuánto gasta un cliente por día para tener más detalle.

---

## 3. ¿Qué descubrí? (Hallazgos Principales)

Después de crear gráficos y analizar los números, encontré 3 cosas clave:

### 🚨 El problema de los contratos mensuales

Los clientes que pagan **mes a mes** son los que más se van.

- _Conclusión:_ Como no tienen compromiso a largo plazo, es muy fácil para ellos cambiarse a otra compañía.

### 💳 Ojo con el "Cheque Electrónico"

Hay algo raro con este método de pago. La gente que lo usa cancela el servicio mucho más que los que usan tarjeta de crédito.

- _Hipótesis:_ Puede que el sistema para pagar con cheque sea difícil de usar o falle mucho.

### 👶 Los primeros meses son críticos

La mayoría de la gente se va **al principio**. Si un cliente aguanta los primeros 6 meses, es muy probable que se quede por años.

---

## 4. Mis Recomendaciones para Telecom X

Para que la empresa deje de perder dinero, propongo:

1.  **Oferta para contratos largos:** Ofrecer un descuento a quienes se cambien del plan mensual al plan anual. Así aseguramos que se queden.
2.  **Plan "Bienvenida":** Cuidar mucho a los clientes nuevos durante los primeros 3 meses (llamadas de cortesía, soporte rápido) para que no se vayan al principio.
3.  **Revisar los pagos:** Investigar si el pago con cheque electrónico está fallando y arreglarlo.

---

**Autor:** Gregory Cortez.
**Tecnologías:** Python, Pandas, Matplotlib.
