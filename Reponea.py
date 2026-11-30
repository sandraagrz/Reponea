# Reponéa · Análisis reproducible de Limpiezas Albor. Datos ficticios.
# Preparación
from datetime import date, timedelta  # Utiliza fechas sin hora para los cálculos operativos.
from math import ceil  # Redondea cantidades y formatos de compra hacia arriba.
from decimal import Decimal, ROUND_HALF_UP  # Conserva precisión monetaria y redondea céntimos.
HOY = date(2026, 11, 27)  # Fija la fecha histórica de contraste; la web usa el día del dispositivo para nuevas operaciones.
DIA = timedelta(days=1)  # Representa un avance de un día natural.

# Datos de referencia
PRODUCTOS = [  # Catálogo con identificador, nombre, unidades por caja, reserva deseada, plazo y cobertura.
    ('P1', 'Fregasuelos cítrico', 12, 5, 3, 10),  # Parámetros del producto P1, en su propia unidad.
    ('P2', 'Guantes de nitrilo M', 4, 5, 2, 10),  # Parámetros del producto P2, en su propia unidad.
    ('P3', 'Bayetas de microfibra', 6, 5, 4, 10),  # Parámetros del producto P3, en su propia unidad.
    ('P4', 'Limpiacristales', 8, 5, 3, 10),  # Parámetros del producto P4, en su propia unidad.
    ('P5', 'Bolsas de basura 30 L', 10, 5, 2, 10),  # Parámetros del producto P5, en su propia unidad.
    ('P6', 'Desengrasante', 12, 2, 4, 10),  # Parámetros del producto P6, en su propia unidad.
    ('P7', 'Lejía de limpieza', 4, 2, 3, 10),  # Parámetros del producto P7, en su propia unidad.
    ('P8', 'Limpiador de muebles', 6, 2, 2, 10),  # Parámetros del producto P8, en su propia unidad.
    ('P9', 'Amoniaco perfumado', 8, 2, 4, 10),  # Parámetros del producto P9, en su propia unidad.
    ('P10', 'Fregona de algodón', 10, 2, 3, 10),  # Parámetros del producto P10, en su propia unidad.
    ('P11', 'Papel higiénico', 12, 2, 2, 10),  # Parámetros del producto P11, en su propia unidad.
    ('P12', 'Papel de manos', 4, 2, 4, 10),  # Parámetros del producto P12, en su propia unidad.
    ('P13', 'Jabón de manos', 6, 2, 3, 10),  # Parámetros del producto P13, en su propia unidad.
    ('P14', 'Estropajos suaves', 8, 2, 2, 10),  # Parámetros del producto P14, en su propia unidad.
    ('P15', 'Cepillo de barrer', 10, 2, 4, 10),  # Parámetros del producto P15, en su propia unidad.
    ('P16', 'Recogedor', 12, 2, 3, 10),  # Parámetros del producto P16, en su propia unidad.
    ('P17', 'Cubos de limpieza', 4, 2, 2, 10),  # Parámetros del producto P17, en su propia unidad.
    ('P18', 'Bolsas de basura 100 L', 6, 2, 4, 10),  # Parámetros del producto P18, en su propia unidad.
    ('P19', 'Guantes de nitrilo L', 8, 2, 3, 10),  # Parámetros del producto P19, en su propia unidad.
    ('P20', 'Mopa plana', 10, 2, 2, 10),  # Parámetros del producto P20, en su propia unidad.
]  # Cierra la tabla de catálogo con identificador, nombre, unidades por caja, reserva deseada, plazo y cobertura.

MOVIMIENTOS = [  # Movimientos con producto, fecha, cantidad firmada y tipo.
    ('P1', '2026-06-01', 45, 'Inicial'),  # Movimiento MOV-001 de Apertura.
    ('P2', '2026-06-01', 12, 'Inicial'),  # Movimiento MOV-002 de Apertura.
    ('P3', '2026-06-01', 47, 'Inicial'),  # Movimiento MOV-003 de Apertura.
    ('P4', '2026-06-01', 48, 'Inicial'),  # Movimiento MOV-004 de Apertura.
    ('P5', '2026-06-01', 49, 'Inicial'),  # Movimiento MOV-005 de Apertura.
    ('P6', '2026-06-01', 50, 'Inicial'),  # Movimiento MOV-006 de Apertura.
    ('P7', '2026-06-01', 51, 'Inicial'),  # Movimiento MOV-007 de Apertura.
    ('P8', '2026-06-01', 52, 'Inicial'),  # Movimiento MOV-008 de Apertura.
    ('P9', '2026-06-01', 53, 'Inicial'),  # Movimiento MOV-009 de Apertura.
    ('P10', '2026-06-01', 54, 'Inicial'),  # Movimiento MOV-010 de Apertura.
    ('P11', '2026-06-01', 55, 'Inicial'),  # Movimiento MOV-011 de Apertura.
    ('P12', '2026-06-01', 56, 'Inicial'),  # Movimiento MOV-012 de Apertura.
    ('P13', '2026-06-01', 57, 'Inicial'),  # Movimiento MOV-013 de Apertura.
    ('P14', '2026-06-01', 58, 'Inicial'),  # Movimiento MOV-014 de Apertura.
    ('P15', '2026-06-01', 59, 'Inicial'),  # Movimiento MOV-015 de Apertura.
    ('P16', '2026-06-01', 60, 'Inicial'),  # Movimiento MOV-016 de Apertura.
    ('P17', '2026-06-01', 61, 'Inicial'),  # Movimiento MOV-017 de Apertura.
    ('P18', '2026-06-01', 62, 'Inicial'),  # Movimiento MOV-018 de Apertura.
    ('P19', '2026-06-01', 63, 'Inicial'),  # Movimiento MOV-019 de Apertura.
    ('P20', '2026-06-01', 64, 'Inicial'),  # Movimiento MOV-020 de Apertura.
    ('P7', '2026-06-03', 4, 'Recepción'),  # Movimiento MOV-021 de COM-001.
    ('P10', '2026-06-04', 20, 'Recepción'),  # Movimiento MOV-022 de COM-002.
    ('P13', '2026-06-05', 18, 'Recepción'),  # Movimiento MOV-023 de COM-003.
    ('P1', '2026-06-03', -4, 'Salida'),  # Movimiento MOV-024 de REP-001.
    ('P8', '2026-06-04', -5, 'Salida'),  # Movimiento MOV-025 de REP-002.
    ('P9', '2026-06-05', -2, 'Salida'),  # Movimiento MOV-026 de REP-003.
    ('P10', '2026-06-08', -3, 'Salida'),  # Movimiento MOV-027 de REP-004.
    ('P11', '2026-06-09', -4, 'Salida'),  # Movimiento MOV-028 de REP-005.
    ('P12', '2026-06-10', -5, 'Salida'),  # Movimiento MOV-029 de REP-006.
    ('P13', '2026-06-11', -2, 'Salida'),  # Movimiento MOV-030 de REP-007.
    ('P14', '2026-06-12', -3, 'Salida'),  # Movimiento MOV-031 de REP-008.
    ('P8', '2026-07-03', 12, 'Recepción'),  # Movimiento MOV-032 de COM-004.
    ('P11', '2026-07-06', 36, 'Recepción'),  # Movimiento MOV-033 de COM-005.
    ('P14', '2026-07-07', 8, 'Recepción'),  # Movimiento MOV-034 de COM-006.
    ('P1', '2026-07-03', -5, 'Salida'),  # Movimiento MOV-035 de REP-009.
    ('P9', '2026-07-06', -2, 'Salida'),  # Movimiento MOV-036 de REP-010.
    ('P10', '2026-07-07', -3, 'Salida'),  # Movimiento MOV-037 de REP-011.
    ('P11', '2026-07-08', -4, 'Salida'),  # Movimiento MOV-038 de REP-012.
    ('P12', '2026-07-09', -5, 'Salida'),  # Movimiento MOV-039 de REP-013.
    ('P13', '2026-07-10', -2, 'Salida'),  # Movimiento MOV-040 de REP-014.
    ('P14', '2026-07-13', -3, 'Salida'),  # Movimiento MOV-041 de REP-015.
    ('P15', '2026-07-14', -4, 'Salida'),  # Movimiento MOV-042 de REP-016.
    ('P9', '2026-08-04', 24, 'Recepción'),  # Movimiento MOV-043 de COM-007.
    ('P12', '2026-08-04', 4, 'Recepción'),  # Movimiento MOV-044 de COM-008.
    ('P15', '2026-08-05', 20, 'Recepción'),  # Movimiento MOV-045 de COM-009.
    ('P1', '2026-08-04', -2, 'Salida'),  # Movimiento MOV-046 de REP-017.
    ('P10', '2026-08-05', -3, 'Salida'),  # Movimiento MOV-047 de REP-018.
    ('P11', '2026-08-06', -4, 'Salida'),  # Movimiento MOV-048 de REP-019.
    ('P12', '2026-08-07', -5, 'Salida'),  # Movimiento MOV-049 de REP-020.
    ('P13', '2026-08-10', -2, 'Salida'),  # Movimiento MOV-050 de REP-021.
    ('P14', '2026-08-11', -3, 'Salida'),  # Movimiento MOV-051 de REP-022.
    ('P15', '2026-08-12', -4, 'Salida'),  # Movimiento MOV-052 de REP-023.
    ('P16', '2026-08-13', -5, 'Salida'),  # Movimiento MOV-053 de REP-024.
    ('P10', '2026-09-03', 10, 'Recepción'),  # Movimiento MOV-054 de COM-010.
    ('P13', '2026-09-04', 12, 'Recepción'),  # Movimiento MOV-055 de COM-011.
    ('P16', '2026-09-07', 36, 'Recepción'),  # Movimiento MOV-056 de COM-012.
    ('P1', '2026-09-03', -3, 'Salida'),  # Movimiento MOV-057 de REP-025.
    ('P11', '2026-09-04', -4, 'Salida'),  # Movimiento MOV-058 de REP-026.
    ('P12', '2026-09-07', -5, 'Salida'),  # Movimiento MOV-059 de REP-027.
    ('P13', '2026-09-08', -2, 'Salida'),  # Movimiento MOV-060 de REP-028.
    ('P14', '2026-09-09', -3, 'Salida'),  # Movimiento MOV-061 de REP-029.
    ('P15', '2026-09-10', -4, 'Salida'),  # Movimiento MOV-062 de REP-030.
    ('P16', '2026-09-11', -5, 'Salida'),  # Movimiento MOV-063 de REP-031.
    ('P17', '2026-09-14', -2, 'Salida'),  # Movimiento MOV-064 de REP-032.
    ('P11', '2026-10-05', 24, 'Recepción'),  # Movimiento MOV-065 de COM-013.
    ('P14', '2026-10-06', 24, 'Recepción'),  # Movimiento MOV-066 de COM-014.
    ('P17', '2026-10-06', 4, 'Recepción'),  # Movimiento MOV-067 de COM-015.
    ('P1', '2026-10-05', -4, 'Salida'),  # Movimiento MOV-068 de REP-033.
    ('P12', '2026-10-06', -5, 'Salida'),  # Movimiento MOV-069 de REP-034.
    ('P13', '2026-10-07', -2, 'Salida'),  # Movimiento MOV-070 de REP-035.
    ('P14', '2026-10-08', -3, 'Salida'),  # Movimiento MOV-071 de REP-036.
    ('P15', '2026-10-09', -4, 'Salida'),  # Movimiento MOV-072 de REP-037.
    ('P16', '2026-10-12', -5, 'Salida'),  # Movimiento MOV-073 de REP-038.
    ('P17', '2026-10-13', -2, 'Salida'),  # Movimiento MOV-074 de REP-039.
    ('P18', '2026-10-14', -3, 'Salida'),  # Movimiento MOV-075 de REP-040.
    ('P12', '2026-11-03', 12, 'Recepción'),  # Movimiento MOV-076 de COM-016.
    ('P15', '2026-11-04', 10, 'Recepción'),  # Movimiento MOV-077 de COM-017.
    ('P18', '2026-11-05', 12, 'Recepción'),  # Movimiento MOV-078 de COM-018.
    ('P1', '2026-11-03', -5, 'Salida'),  # Movimiento MOV-079 de REP-041.
    ('P13', '2026-11-04', -2, 'Salida'),  # Movimiento MOV-080 de REP-042.
    ('P14', '2026-11-05', -3, 'Salida'),  # Movimiento MOV-081 de REP-043.
    ('P15', '2026-11-06', -4, 'Salida'),  # Movimiento MOV-082 de REP-044.
    ('P16', '2026-11-09', -5, 'Salida'),  # Movimiento MOV-083 de REP-045.
    ('P17', '2026-11-10', -2, 'Salida'),  # Movimiento MOV-084 de REP-046.
    ('P18', '2026-11-11', -3, 'Salida'),  # Movimiento MOV-085 de REP-047.
    ('P1', '2026-11-12', -4, 'Salida'),  # Movimiento MOV-086 de REP-048.
    ('P1', '2026-11-27', -3, 'Salida'),  # Movimiento MOV-087 de REP-050.
    ('P6', '2026-11-27', -4, 'Salida'),  # Movimiento MOV-088 de REP-051.
    ('P1', '2026-11-19', 24, 'Recepción'),  # Movimiento MOV-089 de COM-021.
]  # Cierra la tabla de movimientos con producto, fecha, cantidad firmada y tipo.

LINEAS = [  # Líneas con producto, cantidad, reserva, envío, recepción, devolución, cancelación y fecha límite.
    ('P1', 4, 0, 4, 4, 0, 0, '2026-06-12'),  # Línea de SOL-001 para el centro C1.
    ('P8', 5, 0, 5, 5, 0, 0, '2026-06-12'),  # Línea de SOL-002 para el centro C2.
    ('P9', 2, 0, 2, 2, 0, 0, '2026-06-12'),  # Línea de SOL-003 para el centro C3.
    ('P10', 3, 0, 3, 3, 0, 0, '2026-06-12'),  # Línea de SOL-004 para el centro C4.
    ('P11', 4, 0, 4, 4, 0, 0, '2026-06-19'),  # Línea de SOL-005 para el centro C5.
    ('P12', 5, 0, 5, 5, 0, 0, '2026-06-19'),  # Línea de SOL-006 para el centro C6.
    ('P13', 2, 0, 2, 2, 0, 0, '2026-06-19'),  # Línea de SOL-007 para el centro C7.
    ('P14', 3, 0, 3, 3, 0, 0, '2026-06-19'),  # Línea de SOL-008 para el centro C8.
    ('P1', 5, 0, 5, 5, 0, 0, '2026-07-10'),  # Línea de SOL-009 para el centro C1.
    ('P9', 2, 0, 2, 2, 0, 0, '2026-07-10'),  # Línea de SOL-010 para el centro C2.
    ('P10', 3, 0, 3, 3, 0, 0, '2026-07-17'),  # Línea de SOL-011 para el centro C3.
    ('P11', 4, 0, 4, 4, 0, 0, '2026-07-17'),  # Línea de SOL-012 para el centro C4.
    ('P12', 5, 0, 5, 5, 0, 0, '2026-07-17'),  # Línea de SOL-013 para el centro C5.
    ('P13', 2, 0, 2, 2, 0, 0, '2026-07-17'),  # Línea de SOL-014 para el centro C6.
    ('P14', 3, 0, 3, 3, 0, 0, '2026-07-17'),  # Línea de SOL-015 para el centro C7.
    ('P15', 4, 0, 4, 4, 0, 0, '2026-07-24'),  # Línea de SOL-016 para el centro C8.
    ('P1', 2, 0, 2, 2, 0, 0, '2026-08-14'),  # Línea de SOL-017 para el centro C1.
    ('P10', 3, 0, 3, 3, 0, 0, '2026-08-14'),  # Línea de SOL-018 para el centro C2.
    ('P11', 4, 0, 4, 4, 0, 0, '2026-08-14'),  # Línea de SOL-019 para el centro C3.
    ('P12', 5, 0, 5, 5, 0, 0, '2026-08-14'),  # Línea de SOL-020 para el centro C4.
    ('P13', 2, 0, 2, 2, 0, 0, '2026-08-14'),  # Línea de SOL-021 para el centro C5.
    ('P14', 3, 0, 3, 3, 0, 0, '2026-08-21'),  # Línea de SOL-022 para el centro C6.
    ('P15', 4, 0, 4, 4, 0, 0, '2026-08-21'),  # Línea de SOL-023 para el centro C7.
    ('P16', 5, 0, 5, 5, 0, 0, '2026-08-21'),  # Línea de SOL-024 para el centro C8.
    ('P1', 3, 0, 3, 3, 0, 0, '2026-09-11'),  # Línea de SOL-025 para el centro C1.
    ('P11', 4, 0, 4, 4, 0, 0, '2026-09-11'),  # Línea de SOL-026 para el centro C2.
    ('P12', 5, 0, 5, 5, 0, 0, '2026-09-11'),  # Línea de SOL-027 para el centro C3.
    ('P13', 2, 0, 2, 2, 0, 0, '2026-09-18'),  # Línea de SOL-028 para el centro C4.
    ('P14', 3, 0, 3, 3, 0, 0, '2026-09-18'),  # Línea de SOL-029 para el centro C5.
    ('P15', 4, 0, 4, 4, 0, 0, '2026-09-18'),  # Línea de SOL-030 para el centro C6.
    ('P16', 5, 0, 5, 5, 0, 0, '2026-09-18'),  # Línea de SOL-031 para el centro C7.
    ('P17', 2, 0, 2, 2, 0, 0, '2026-09-18'),  # Línea de SOL-032 para el centro C8.
    ('P1', 4, 0, 4, 4, 0, 0, '2026-10-09'),  # Línea de SOL-033 para el centro C1.
    ('P12', 5, 0, 5, 5, 0, 0, '2026-10-16'),  # Línea de SOL-034 para el centro C2.
    ('P13', 2, 0, 2, 2, 0, 0, '2026-10-16'),  # Línea de SOL-035 para el centro C3.
    ('P14', 3, 0, 3, 3, 0, 0, '2026-10-16'),  # Línea de SOL-036 para el centro C4.
    ('P15', 4, 0, 4, 4, 0, 0, '2026-10-16'),  # Línea de SOL-037 para el centro C5.
    ('P16', 5, 0, 5, 5, 0, 0, '2026-10-16'),  # Línea de SOL-038 para el centro C6.
    ('P17', 2, 0, 2, 2, 0, 0, '2026-10-23'),  # Línea de SOL-039 para el centro C7.
    ('P18', 3, 0, 3, 3, 0, 0, '2026-10-23'),  # Línea de SOL-040 para el centro C8.
    ('P1', 5, 0, 5, 5, 0, 0, '2026-11-13'),  # Línea de SOL-041 para el centro C1.
    ('P13', 2, 0, 2, 2, 0, 0, '2026-11-13'),  # Línea de SOL-042 para el centro C2.
    ('P14', 3, 0, 3, 3, 0, 0, '2026-11-13'),  # Línea de SOL-043 para el centro C3.
    ('P15', 4, 0, 4, 4, 0, 0, '2026-11-13'),  # Línea de SOL-044 para el centro C4.
    ('P16', 5, 0, 5, 5, 0, 0, '2026-11-13'),  # Línea de SOL-045 para el centro C5.
    ('P17', 2, 0, 2, 2, 0, 0, '2026-11-20'),  # Línea de SOL-046 para el centro C6.
    ('P18', 3, 0, 3, 3, 0, 0, '2026-11-20'),  # Línea de SOL-047 para el centro C7.
    ('P1', 4, 0, 4, 4, 0, 0, '2026-11-20'),  # Línea de SOL-048 para el centro C8.
    ('P2', 7, 0, 0, 0, 0, 0, '2026-11-30'),  # Línea de SOL-049 para el centro C1.
    ('P3', 2, 0, 0, 0, 0, 0, '2026-12-04'),  # Línea de SOL-049 para el centro C1.
    ('P2', 9, 0, 0, 0, 0, 0, '2026-11-30'),  # Línea de SOL-050 para el centro C4.
    ('P4', 3, 3, 0, 0, 0, 0, '2026-11-27'),  # Línea de SOL-051 para el centro C2.
    ('P5', 3, 3, 0, 0, 0, 0, '2026-12-04'),  # Línea de SOL-052 para el centro C5.
    ('P1', 3, 0, 3, 0, 0, 0, '2026-12-04'),  # Línea de SOL-053 para el centro C3.
    ('P6', 4, 0, 4, 2, 0, 0, '2026-12-04'),  # Línea de SOL-054 para el centro C6.
]  # Cierra la tabla de líneas con producto, cantidad, reserva, envío, recepción, devolución, cancelación y fecha límite.

COMPRAS = [  # Compras con pedido, fecha, llegada, pago, fecha de pago, descuento, portes, IVA y artículos.
    ('COM-001', '2026-06-01', '2026-06-03', True, '2026-06-01', 0, 3, 2.29, [('P7', 1, 4, 19.9, 4)]),  # Datos y líneas de COM-001 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-002', '2026-06-02', '2026-06-04', True, '2026-06-02', 0, 3, 5.27, [('P10', 2, 10, 24.85, 20)]),  # Datos y líneas de COM-002 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-003', '2026-06-03', '2026-06-05', True, '2026-06-03', 0, 3, 9.24, [('P13', 3, 6, 29.8, 18)]),  # Datos y líneas de COM-003 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-004', '2026-07-01', '2026-07-03', True, '2026-07-01', 0, 3, 4.61, [('P8', 2, 6, 21.55, 12)]),  # Datos y líneas de COM-004 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-005', '2026-07-02', '2026-07-06', True, '2026-07-02', 0, 3, 8.25, [('P11', 3, 12, 26.5, 36)]),  # Datos y líneas de COM-005 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-006', '2026-07-03', '2026-07-07', True, '2026-07-03', 0, 3, 3.45, [('P14', 1, 8, 31.45, 8)]),  # Datos y líneas de COM-006 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-007', '2026-08-01', '2026-08-04', True, '2026-08-01', 0, 3, 7.26, [('P9', 3, 8, 23.2, 24)]),  # Datos y líneas de COM-007 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-008', '2026-08-02', '2026-08-04', True, '2026-08-02', 0, 3, 3.12, [('P12', 1, 4, 28.15, 4)]),  # Datos y líneas de COM-008 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-009', '2026-08-03', '2026-08-05', True, '2026-08-03', 0, 3, 6.92, [('P15', 2, 10, 33.1, 20)]),  # Datos y líneas de COM-009 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-010', '2026-09-01', '2026-09-03', True, '2026-09-01', 0, 3, 2.79, [('P10', 1, 10, 24.85, 10)]),  # Datos y líneas de COM-010 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-011', '2026-09-02', '2026-09-04', True, '2026-09-02', 0, 3, 6.26, [('P13', 2, 6, 29.8, 12)]),  # Datos y líneas de COM-011 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-012', '2026-09-03', '2026-09-07', True, '2026-09-03', 0, 3, 10.73, [('P16', 3, 12, 34.75, 36)]),  # Datos y líneas de COM-012 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-013', '2026-10-01', '2026-10-05', True, '2026-10-01', 0, 3, 5.6, [('P11', 2, 12, 26.5, 24)]),  # Datos y líneas de COM-013 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-014', '2026-10-02', '2026-10-06', True, '2026-10-02', 0, 3, 9.74, [('P14', 3, 8, 31.45, 24)]),  # Datos y líneas de COM-014 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-015', '2026-10-03', '2026-10-06', True, '2026-10-03', 0, 3, 3.94, [('P17', 1, 4, 36.4, 4)]),  # Datos y líneas de COM-015 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-016', '2026-11-01', '2026-11-03', True, '2026-11-01', 0, 3, 8.74, [('P12', 3, 4, 28.15, 12)]),  # Datos y líneas de COM-016 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-017', '2026-11-02', '2026-11-04', True, '2026-11-02', 0, 3, 3.61, [('P15', 1, 10, 33.1, 10)]),  # Datos y líneas de COM-017 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-018', '2026-11-03', '2026-11-05', True, '2026-11-03', 0, 3, 7.91, [('P18', 2, 6, 38.05, 12)]),  # Datos y líneas de COM-018 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-019', '2026-11-25', '2026-12-02', True, '2026-11-25', 0, 3, 3.8, [('P2', 3, 4, 11.65, 0)]),  # Datos y líneas de COM-019 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-020', '2026-11-24', '2026-11-30', False, '', 0, 3, 3.62, [('P5', 2, 10, 16.6, 0)]),  # Datos y líneas de COM-020 (cajas, conversión, precio por caja y unidades recibidas).
    ('COM-021', '2026-11-16', '2026-11-19', False, '', 0, 3, 2.3, [('P1', 2, 12, 10, 24)]),  # Datos y líneas de COM-021 (cajas, conversión, precio por caja y unidades recibidas).
]  # Cierra la tabla de compras con pedido, fecha, llegada, pago, fecha de pago, descuento, portes, iva y artículos.

# Datos ficticios y editables de la empresa compradora.
EMPRESA_COMPRADORA = {
    "razon_social": "Limpiezas Albor, S.L.",
    "nombre_comercial": "Limpiezas Albor",
    "cif": "B00000000",
    "direccion_fiscal": "Calle del Ejemplo 12, 28342 Valdemoro (Madrid)",
    "direccion_entrega": "Avenida de la Demostración 8, 28342 Valdemoro (Madrid)",
    "banco": "Banco Demo",
    "iban": "ES00 0000 0000 0000 0000 0000",
    "forma_pago": "Transferencia bancaria",
    "vencimiento_dias": 30,
}

# Reglas del almacén y compras
def laborable(dia):  # Decide si el día forma parte de la semana de trabajo.
    return dia.weekday() < 5  # De lunes (0) a viernes (4) cuenta como laborable.

def avanzar(dia, cantidad):  # Avanza una cantidad de días de trabajo desde la fecha indicada.
    while cantidad > 0:  # Continúa mientras falten días por contar.
        dia += DIA  # Pasa al siguiente día natural.
        if laborable(dia):  # Comprueba si se puede contabilizar.
            cantidad -= 1  # Descuenta un día laborable pendiente.
    return dia  # Devuelve la fecha alcanzada.

def existencias(producto):  # Calcula físico, reservado y disponible para una sola referencia.
    fisico = sum(m[2] for m in MOVIMIENTOS if m[0] == producto)  # Suma entradas y salidas con signo.
    reserva = sum(l[2] for l in LINEAS if l[0] == producto)  # Acumula reservas vigentes de las solicitudes.
    return fisico, reserva, fisico - reserva  # Mantiene separadas las tres magnitudes.

def validar():  # Comprueba el conjunto de referencia antes de analizarlo.
    ids = {p[0] for p in PRODUCTOS}  # Recoge los identificadores admitidos.
    assert len(ids) == len(PRODUCTOS)  # Rechaza identificadores de producto repetidos.
    for clave, _, factor, seguridad, plazo, periodo in PRODUCTOS:  # Revisa los parámetros por referencia.
        assert factor >= 1 and plazo >= 1 and periodo >= 1 and seguridad >= 0  # Exige parámetros válidos.
        fisico, reserva, libre = existencias(clave)  # Calcula el balance de ese producto.
        assert 0 <= reserva <= fisico and libre >= 0  # Evita compromisos superiores al almacén.
    for clave, pedida, reserva, enviada, recibida, vuelta, cancelada, limite in LINEAS:  # Revisa cada necesidad.
        assert clave in ids and min(pedida, reserva, enviada, recibida, vuelta, cancelada) >= 0  # Verifica cantidades e identificador.
        assert recibida + vuelta <= enviada and enviada - vuelta + reserva + cancelada <= pedida  # Comprueba la trazabilidad.
        assert laborable(date.fromisoformat(limite))  # Comprueba que el límite es un día laborable.
    for compra in COMPRAS:  # Revisa las recepciones de las compras de referencia.
        for clave, cajas, factor, precio, recibido in compra[8]:  # Desglosa cada línea de compra.
            assert clave in ids and cajas > 0 and factor > 0 and precio >= 0  # Verifica producto, formato y precio.
            assert 0 <= recibido <= cajas * factor  # Impide recibir más unidades de las pedidas.
    return True  # Indica que todas las comprobaciones anteriores se superaron.

def reposicion(producto):  # Calcula las cajas propuestas y la falta anterior al plazo.
    _, _, factor, seguridad, plazo, periodo = next(p for p in PRODUCTOS if p[0] == producto)  # Recupera la ficha del producto.
    inicio = HOY - 89 * DIA  # Abre una ventana inclusiva de noventa días naturales.
    dias_trabajo = sum(laborable(inicio + i * DIA) for i in range(90))  # Cuenta solo lunes a viernes.
    salidas = [-q for p, fecha, q, tipo in MOVIMIENTOS if p == producto and tipo == "Salida" and inicio <= date.fromisoformat(fecha) <= HOY]  # Selecciona salidas físicas.
    ritmo = sum(salidas) / dias_trabajo  # Estima salidas por día de trabajo.
    libre = existencias(producto)[2]  # Parte del disponible tras restar reservas.
    horizonte = avanzar(HOY, plazo + periodo)  # Incluye plazo y periodo de abastecimiento.
    primera_llegada = avanzar(HOY, plazo)  # Separa el riesgo que una compra normal ya no remedia.
    obligaciones = []  # Guardará cantidades abiertas sin asignar con su fecha límite.
    for clave, q, res, enviada, _, vuelta, cancelada, limite in LINEAS:  # Examina las líneas de todas las solicitudes.
        if clave == producto:  # Usa solo la referencia analizada.
            obligaciones.append((date.fromisoformat(limite), max(0, q - cancelada - enviada + vuelta - res)))  # Evita duplicar reservas y salidas.
    entradas = []  # Guardará unidades pendientes y fecha de llegada.
    for compra in COMPRAS:  # Recorre pedidos, estén pagados o pendientes de pago.
        llegada = date.fromisoformat(compra[2])  # Recupera la fecha prevista de recepción.
        for clave, cajas, conversion, _, recibida in compra[8]:  # Conserva el formato histórico de la compra.
            if clave == producto and llegada >= HOY:  # Ignora llegadas vencidas pendientes de revisión.
                entradas.append((llegada, cajas * conversion - recibida))  # Solo usa la porción pendiente de recibir.
    dia, transcurridos, deficit, temprano = HOY, 0, 0, 0  # Inicializa el recorrido diario.
    while dia <= horizonte:  # Evalúa cada fecha y conserva el mayor déficit.
        transcurridos += int(dia != HOY and laborable(dia))  # Acumula los días de salida previstos.
        comprometido = sum(q for fecha, q in obligaciones if fecha <= dia)  # Cuenta necesidades ya exigibles.
        llegada = sum(q for fecha, q in entradas if fecha <= dia)  # Cuenta llegadas a tiempo para ese día.
        saldo = libre + llegada - max(comprometido, ceil(ritmo * transcurridos))  # Usa el mayor de necesidad conocida y ritmo, sin sumarlos.
        if dia < primera_llegada:  # Una compra nueva no llegaría antes del plazo habitual.
            temprano = max(temprano, -saldo)  # Registra la falta sin solución a tiempo.
        else:  # Desde la primera llegada se puede proponer una compra normal.
            deficit = max(deficit, seguridad - saldo)  # Incluye la reserva deseada.
        dia += DIA  # Pasa a la fecha siguiente.
    return ceil(deficit / factor), temprano  # Redondea a cajas completas y devuelve también el riesgo previo.

def importe(compra):  # Obtiene el total registrado de una compra.
    base = sum(Decimal(str(l[3])) * l[1] for l in compra[8])  # Multiplica cajas por precio de caja.
    base += Decimal(str(compra[6])) - Decimal(str(compra[5]))  # Suma portes y resta descuento.
    return (base + Decimal(str(compra[7]))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)  # Añade el IVA registrado y redondea.

def resumen(desde="2026-06-01", hasta="2026-11-27"):  # Resume compras por fecha de pedido y pagos por fecha de pago.
    compras = sum(importe(o) for o in COMPRAS if desde <= o[1] <= hasta)  # Suma compras del periodo.
    pagos = sum(importe(o) for o in COMPRAS if o[3] and desde <= o[4] <= hasta)  # Revisa el periodo en que se pagó realmente.
    pendiente = sum(importe(o) for o in COMPRAS if not o[3] and desde <= o[1] <= hasta)  # Suma el saldo de las compras seleccionadas.
    return compras, pagos, pendiente  # Devuelve los tres indicadores monetarios.


# Comprobación reproducible
assert validar()  # Ejecuta controles sobre el conjunto inicial.
assert avanzar(HOY, 1).isoformat() == "2026-11-30"  # Verifica la urgencia de viernes a lunes.
assert existencias("P1") == (39, 0, 39)  # Contrasta el fregasuelos con la ficha del almacén.
assert existencias("P4") == (48, 3, 45)  # Reproduce una referencia que ya tiene reserva.
assert reposicion("P2") == (3, 4)  # Comprueba tres cajas propuestas y cuatro unidades en riesgo temprano.
for clave in ("P1", "P2", "P4"):  # Presenta tres situaciones distintas para clase.
    print(clave, "· físico/reservado/disponible:", existencias(clave), "· cajas propuestas y falta temprana:", reposicion(clave))  # Muestra cálculos comparables con el HTML.
print("Compras / pagos / pendiente (€):", *resumen())  # Presenta importes del ciclo de seis meses.

