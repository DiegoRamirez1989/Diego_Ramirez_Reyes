import uuid

TASAS_DE_CAMBIO = {
    'Dolar': 0.00103,  
    'Euro': 0.0009,   
    'Bolivares': 0.150057 
}

LIMITE_DOLARES = 10000

def procesar_remesa(monto_clp, moneda_destino):
   
    tasa_cambio = TASAS_DE_CAMBIO.get(moneda_destino)
    if tasa_cambio is None:
        return {'estado': 'Operacion rechazada', 'mensaje': f'Moneda {moneda_destino} no válida.'}

   
    monto_final_dolares = monto_clp * TASAS_DE_CAMBIO['Dolar']
    if monto_final_dolares > LIMITE_DOLARES:
        return {'estado': 'Operacion rechazada', 'mensaje': f'Monto excede el límite de ${LIMITE_DOLARES} USD.'}

    
    comision = monto_clp * 0.001  
    monto_neto = monto_clp - comision
    monto_destino = monto_neto * tasa_cambio
    
    id_comprobante = str(uuid.uuid4())
    
    return {
        'estado': 'aprobada',
        'comprobante': {
            'id': id_comprobante,
            'monto_origen_clp': monto_clp,
            'comision_clp': comision,
            'monto_final_moneda_destino': monto_destino,
            'moneda_destino': moneda_destino
        }
    }

resultado_usd = procesar_remesa(100, 'Dolar')
print("Resultado Dolares:", resultado_usd)

