/* =====================================================================
   CAMBIO DE HOY Y COMISIONES · RK Market
   Este es el ÚNICO archivo que tienes que tocar para actualizar
   la calculadora de envíos.

   Cómo actualizarlo cada día:
   1. Pon la fecha y hora de HOY en "actualizado", con este formato:
      '16/12/2026 10:00'. Si la fecha no es la de hoy, la web NO enseña
      los cambios de las plataformas (así nunca se muestra un cambio viejo).
   2. En cada plataforma, en "cambio", escribe cuánto recibe la familia
      por 1 € en cada país (lo que te marca el sistema de Western Union,
      Ria o MoneyGram ese día). Usa PUNTO para los decimales: 3712.5
        CO = pesos colombianos (COP)   VE = bolívares (VES)
        PY = guaraníes (PYG)           EC = dólares (USD)
        PE = soles (PEN)               HN = lempiras (HNL)
        MA = dírhams (MAD)
   3. En "comision" escribe la comisión fija en euros. Ej.: 4.90
      La comisión NO caduca: se muestra aunque no actualices el cambio.
      Si la comisión cambia según el país, pon un número por país:
        comision: {CO: 4.90, VE: 6, PY: 5, EC: 4.90, PE: 4.90}
   4. Si una plataforma no envía a un país, escribe  no  en ese país.

   Si dejas un valor en  null , la web muestra el cambio de mercado
   como "orientativo" y "Comisión: pregúntanos".
   ===================================================================== */
const CAMBIO = {
  actualizado: '',   // Ej.: '16/12/2026 10:00'

  plataformas: [
    { id: 'wu',  nombre: 'Western Union',
      comision: null,
      cambio: { CO: null, VE: null, PY: null, EC: null, PE: null, HN: null, MA: null } },

    { id: 'ria', nombre: 'Ria',
      // Comisiones de Ria por país (15/12/2026). Falta Ecuador.
      comision: { CO: 5.50, VE: 5, PY: 5.50, EC: null, PE: 5.50, HN: 5.50, MA: 5 },
      cambio: { CO: null, VE: null, PY: null, EC: null, PE: null, HN: null, MA: null } },

    { id: 'mg',  nombre: 'MoneyGram',
      comision: null,
      cambio: { CO: null, VE: null, PY: null, EC: null, PE: null, HN: null, MA: null } }
  ]
};
