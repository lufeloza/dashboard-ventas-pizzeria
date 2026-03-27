import pandas as pd
import random
from datetime import datetime, timedelta

def obtener_datos_ejemplo():
    """Genera datos de ventas ficticios para una pizzería (1 año)."""
    
    data = {
        'order_id': [],
        'order_date': [],
        'pizza_name': [],
        'pizza_category': [],
        'pizza_size': [],
        'quantity': [],
        'unit_price': [],
        'total_price': [],
        'pizza_name_id': [],
    }
    
    categorias = {
        'Classic': ['Classic David', 'Classic Margherita', 'Classic Peppers', 'Classic Cheese', 'Classic Veggie'],
        'Chicken': ['Chicken Dominator', 'Chicken Fiesta', 'Chicken Italiano', 'Chicken Pesto', 'Spicy Chicken'],
        'Supreme': ['Supreme BBQ Chicken', 'Supreme Meats', 'Supreme Seafood', 'Supreme Veggie', 'California Supreme'],
        'Veggie': ['Mediterranean Veggie', 'Spinach & Feta', 'Veggie Delight', 'Veggie ExtravaganZZa', 'Green Salad Pizza']
    }
    
    precios = {
        'Classic': {'S': 12.00, 'M': 15.00, 'L': 18.00, 'XL': 22.00},
        'Chicken': {'S': 14.00, 'M': 17.00, 'L': 20.00, 'XL': 24.00},
        'Supreme': {'S': 16.00, 'M': 19.00, 'L': 22.00, 'XL': 26.00},
        'Veggie': {'S': 13.00, 'M': 16.00, 'L': 19.00, 'XL': 23.00}
    }
    
    tamanos = ['S', 'M', 'L', 'XL']
    
    random.seed(42)
    
    order_id = 1
    for _ in range(1000):
        dias_random = random.randint(0, 364)
        hora_random = random.randint(11, 22)
        fecha = datetime(2015, 1, 1) + timedelta(days=dias_random, hours=hora_random)
        
        num_pizzas = random.choices([1, 2, 3, 4], weights=[40, 30, 20, 10])[0]
        
        for _ in range(num_pizzas):
            categoria = random.choice(list(categorias.keys()))
            pizza = random.choice(categorias[categoria])
            tamanho = random.choice(tamanos)
            cantidad = random.randint(1, 3)
            precio = precios[categoria][tamanho]
            
            data['order_id'].append(f'ORD-{order_id}')
            data['order_date'].append(fecha)
            data['pizza_name'].append(pizza)
            data['pizza_category'].append(categoria)
            data['pizza_size'].append(tamanho)
            data['quantity'].append(cantidad)
            data['unit_price'].append(precio)
            data['total_price'].append(precio * cantidad)
            data['pizza_name_id'].append(f'{pizza}_{tamanho}')
        
        order_id += 1
    
    return pd.DataFrame(data)

def validar_datos(df):
    """Valida que el DataFrame tenga las columnas mínimas requeridas."""
    columnas_requeridas = ['order_date', 'total_price', 'pizza_category', 'pizza_size', 'quantity']
    faltantes = [col for col in columnas_requeridas if col not in df.columns]
    
    if faltantes:
        return False, f"Faltan las columnas: {', '.join(faltantes)}"
    
    # Asegurar que la fecha sea datetime
    try:
        df['order_date'] = pd.to_datetime(df['order_date'])
    except Exception:
        return False, "Error al convertir 'order_date' a formato fecha."
        
    return True, "Validación exitosa"

def procesar_archivo(archivo):
    """Procesa un archivo subido (CSV o Excel)."""
    try:
        if archivo.name.endswith('.csv'):
            df = pd.read_csv(archivo)
        else:
            df = pd.read_excel(archivo)
            
        valido, mensaje = validar_datos(df)
        if not valido:
            return None, mensaje
            
        return df, "Archivo cargado correctamente"
    except Exception as e:
        return None, f"Error al leer el archivo: {str(e)}"

def obtener_insights(df):
    """Genera insights técnicos rápidos sobre los datos."""
    if df.empty:
        return {}
        
    mejor_pizza = df.groupby('pizza_name')['quantity'].sum().idxmax()
    categoria_top = df.groupby('pizza_category')['total_price'].sum().idxmax()
    ticket_promedio = df.groupby('order_id')['total_price'].sum().mean()
    dia_mas_ventas = df.groupby(df['order_date'].dt.day_name())['total_price'].sum().idxmax()
    
    return {
        'mejor_pizza': mejor_pizza,
        'categoria_top': categoria_top,
        'ticket_promedio': ticket_promedio,
        'dia_top': dia_mas_ventas
    }
