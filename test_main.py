import pytest
import pandas as pd
from datetime import datetime
import data_manager as dm

class TestDatos:
    """Tests para la generacion y validación de datos usando data_manager"""
    
    def test_generar_datos(self):
        df = dm.obtener_datos_ejemplo()
        assert len(df) > 0, "Debe generar datos"
        
    def test_validar_datos_correctos(self):
        df = dm.obtener_datos_ejemplo()
        valido, msg = dm.validar_datos(df)
        assert valido is True
        assert msg == "Validación exitosa"
        
    def test_validar_datos_faltantes(self):
        df = dm.obtener_datos_ejemplo()
        df_incompleto = df.drop(columns=['total_price'])
        valido, msg = dm.validar_datos(df_incompleto)
        assert valido is False
        assert "Faltan las columnas" in msg
        
    def test_columnas_requeridas(self):
        df = dm.obtener_datos_ejemplo()
        columnas = ['order_id', 'order_date', 'pizza_name', 'pizza_category', 
                    'pizza_size', 'quantity', 'unit_price', 'total_price']
        for col in columnas:
            assert col in df.columns, f"Columna {col} debe existir"
            
    def test_fechas_validas(self):
        df = dm.obtener_datos_ejemplo()
        assert df['order_date'].min() >= datetime(2015, 1, 1)
        assert df['order_date'].max() <= datetime(2015, 12, 31, 23, 59)
        
    def test_horas_validas(self):
        df = dm.obtener_datos_ejemplo()
        horas = df['order_date'].dt.hour.unique()
        assert all(11 <= h <= 22 for h in horas), "Horas deben estar entre 11 y 22"
        
    def test_categorias_validas(self):
        df = dm.obtener_datos_ejemplo()
        categorias_validas = {'Classic', 'Chicken', 'Supreme', 'Veggie'}
        assert set(df['pizza_category'].unique()) == categorias_validas
        
    def test_tamanos_validos(self):
        df = dm.obtener_datos_ejemplo()
        tamanos_validos = {'S', 'M', 'L', 'XL'}
        assert set(df['pizza_size'].unique()) == tamanos_validos
        
    def test_precios_positivos(self):
        df = dm.obtener_datos_ejemplo()
        assert (df['unit_price'] > 0).all(), "Precios deben ser positivos"
        assert (df['total_price'] > 0).all(), "Total precios deben ser positivos"
        
    def test_calculo_total(self):
        df = dm.obtener_datos_ejemplo()
        assert (df['total_price'] == df['unit_price'] * df['quantity']).all()

class TestAnalisisYInsights:
    """Tests para los analisis e insights"""
    
    @pytest.fixture
    def df(self):
        return dm.obtener_datos_ejemplo()
    
    def test_insights(self, df):
        insights = dm.obtener_insights(df)
        assert 'mejor_pizza' in insights
        assert 'categoria_top' in insights
        assert 'ticket_promedio' in insights
        assert 'dia_top' in insights
        
    def test_insights_vacio(self):
        df_vacio = pd.DataFrame()
        insights = dm.obtener_insights(df_vacio)
        assert insights == {}

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
