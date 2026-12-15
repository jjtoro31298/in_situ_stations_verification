import warnings
warnings.filterwarnings("ignore")
import os
import pandas as pd
import numpy as np
import glob
import pickle
import xarray as xr
import matplotlib as mpl
import matplotlib.pyplot as plt
import geopandas as gpd
import cartopy # Importa cartopy
import cartopy.crs as ccrs # Importa cartopy
from cartopy.feature import ShapelyFeature # Leer shapefiles
from cartopy.io.shapereader import Reader  # Leer shapefiles
from shapely.geometry import Point
import matplotlib.patches as mpatches
from matplotlib.collections import PatchCollection
from matplotlib.patches import Rectangle
import matplotlib.dates as mdates
import matplotlib.gridspec as gridspec

csfont = {'fontname':'serif', 'size':15,'weight' : 500}
mpl.rcParams['font.family'] = 'serif'
mpl.rcParams['font.size'] = 14

#Rutas: carpetas donde se almacenan los datos y las figuras (ejemplos genericos)
ruta_datos = '/ruta/datos/'                    #contiene IDEAM_unido/ (Estaciones_filtro.xlsx y una carpeta por departamento con las series)
ruta_estaciones_isagen = '/ruta/estaciones/'   #contiene Estaciones_Validacion_PPT.csv y 01_ISAGEN/PPT/ (series de las estaciones)
ruta_fig = '/ruta/figuras/'                    #carpeta donde se guardan las figuras generadas

cuencas = ['Jaguas', 'San Carlos', 'Miel I', 'Sogamoso', 'Amoya']

#Mira registro series de ISAGEN
if True:
	filtro = 'sin_filtro' #sin_filtro
	#Data estaciones IDEAM
	ruta_ideam = f'{ruta_datos}IDEAM_unido/'
	data_ideam_total = pd.read_excel(f'{ruta_ideam}Estaciones_filtro.xlsx', sheet_name='estaciones', index_col=0)
	data_ideam_cut = data_ideam_total.loc[:,['Latitud',  'Longitud', 'DEPARTAMENTO']]
	gdf_ideam = gpd.GeoDataFrame(data_ideam_cut, geometry=gpd.points_from_xy(data_ideam_cut['Longitud'], data_ideam_cut['Latitud']), crs='EPSG:4326')


	#Estaciones ISAGEN
	data_estaciones_isagen = pd.read_csv(f'{ruta_estaciones_isagen}Estaciones_Validacion_PPT.csv',index_col=0, sep=';')
	gdf_isagen = gpd.GeoDataFrame(data_estaciones_isagen, geometry=gpd.points_from_xy(data_estaciones_isagen['LON2'], data_estaciones_isagen['LAT2']), crs='EPSG:4326')

	# Proyectar ambos a CRS métrico (metros)
	gdf_ideam_proj = gdf_ideam.to_crs(epsg=3116)
	gdf_isagen_proj = gdf_isagen.to_crs(epsg=3116)
	
	#mirar estaciones cercanas 
	buffer_sel = gdf_ideam_proj.buffer(3000)
	buffer_union = buffer_sel.unary_union
	
	gdf_within_estacion = gdf_isagen_proj[gdf_isagen_proj.geometry.within(buffer_union)]

	pos_estaciones_isagen = np.isin(data_estaciones_isagen.index, gdf_within_estacion.index)

	df_estaciones_isagen_diferentes = data_estaciones_isagen[~pos_estaciones_isagen]
	
	df_estaciones_isagen_diferentes = data_estaciones_isagen
	for cuenca in cuencas[:]:
		print(cuenca)
		if cuenca == 'MielI':name_cuenca = cuenca
		else: name_cuenca = cuenca

		if cuenca == 'San Carlos':
			data_cuenca = df_estaciones_isagen_diferentes[(df_estaciones_isagen_diferentes['Central'] == name_cuenca)|(df_estaciones_isagen_diferentes['Central'] == 'Calderas')]
		else:
			data_cuenca = df_estaciones_isagen_diferentes[df_estaciones_isagen_diferentes.Central == name_cuenca]

		for estacion_buffer in data_cuenca.index:

			#abre serie ISAGEN
			ruta_series_isagen = f'{ruta_estaciones_isagen}01_ISAGEN/PPT/'
			name_file_isagen = f"{data_estaciones_isagen.loc[estacion_buffer, 'File_Name']}.csv"
			data_estacion_isagen_original = pd.read_csv(f'{ruta_series_isagen}{name_file_isagen}',index_col = 0, parse_dates = True)
			data_estacion_isagen_original.index = pd.to_datetime(data_estacion_isagen_original.index)
			if filtro == 'con_filtro': #se aplica filtro de calidad
				data_estacion_isagen_original[data_estacion_isagen_original['Unnamed: 2'] != 51] = np.nan
				
			data_estacion_isagen_original[data_estacion_isagen_original.Valor <0] = np.nan
			data_estacion_isagen = data_estacion_isagen_original.loc[:,['Valor']].resample('D').sum()

			#Grafica series para comparar 
			fi, ff = data_estacion_isagen.index[0], data_estacion_isagen.index[-1]
			val_max = np.nanmax(data_estacion_isagen)
			fig, ax = plt.subplots(1, 1, figsize=(8, 4))

			ax.plot(data_estacion_isagen, label = 'ISAGEN', color = 'k', alpha = 1)
			ax.set_ylabel('PPT mm/día')
			ax.set_title(f'ISAGEN {estacion_buffer} {filtro}', fontsize = 14, fontweight = 'bold')
			ax.set_xlim(fi, ff)
			ax.set_ylim(0, val_max)
			ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))

			ruta_save = f'{ruta_fig}3_Est_ISAGEN/2_Interpolados/{filtro}/{cuenca}/'
			if not os.path.isdir(ruta_save): os.mkdir(ruta_save)
			name_fig = f'PPT_{estacion_buffer}_Series_{cuenca}_{filtro}.png'
			plt.savefig(f'{ruta_save}{name_fig}', bbox_inches='tight', dpi=150)
			plt.close()
			

#Mira estaciones de IDEAM cercanas a las de ISAGEN
if True:
	#Data estaciones IDEAM
	ruta_ideam = f'{ruta_datos}IDEAM_unido/'
	data_ideam_total = pd.read_excel(f'{ruta_ideam}Estaciones_filtro.xlsx', sheet_name='estaciones', index_col=0)
	data_ideam_cut = data_ideam_total.loc[:,['Latitud',  'Longitud', 'DEPARTAMENTO']]
	gdf_ideam = gpd.GeoDataFrame(data_ideam_cut, geometry=gpd.points_from_xy(data_ideam_cut['Longitud'], data_ideam_cut['Latitud']), crs='EPSG:4326')


	#Estaciones ISAGEN
	data_estaciones_isagen = pd.read_csv(f'{ruta_estaciones_isagen}Estaciones_Validacion_PPT.csv',index_col=0, sep=';')
	gdf_isagen = gpd.GeoDataFrame(data_estaciones_isagen, geometry=gpd.points_from_xy(data_estaciones_isagen['LON2'], data_estaciones_isagen['LAT2']), crs='EPSG:4326')

	# Proyectar ambos a CRS métrico (metros)
	gdf_ideam_proj = gdf_ideam.to_crs(epsg=3116)
	gdf_isagen_proj = gdf_isagen.to_crs(epsg=3116)


	df_estaciones_cercanas = pd.DataFrame(columns=['Cuenca', 'Estación IDEAM cercana'])
	for cuenca in cuencas[:]:
		print(cuenca)
		if cuenca == 'MielI':name_cuenca = cuenca
		else: name_cuenca = cuenca
		
		if cuenca == 'San Carlos':
			data_cuenca = gdf_isagen_proj[(gdf_isagen_proj['Central'] == name_cuenca)|(gdf_isagen_proj['Central'] == 'Calderas')]
		else:
			data_cuenca = gdf_isagen_proj[gdf_isagen_proj['Central'] == name_cuenca]
		
		#mirar estaciones cercanas 

		buffer_sel = data_cuenca.buffer(3000)
		
		for estacion_buffer in buffer_sel.index:
			polygon_estacion = buffer_sel[estacion_buffer]
			gdf_within_estacion = gdf_ideam_proj[gdf_ideam_proj.geometry.within(polygon_estacion)]

			if len(gdf_within_estacion) != 0:
				print(estacion_buffer)

				if len(gdf_within_estacion) >1:
					punto_cuenca = data_cuenca.loc[estacion_buffer].geometry 
					gdf_within_estacion['distancia'] = gdf_within_estacion.geometry.distance(punto_cuenca)
					gdf_within_estacion = gdf_within_estacion.loc[[gdf_within_estacion['distancia'].idxmin()]].copy()
				
				df_estaciones_cercanas.loc[estacion_buffer, 'Cuenca'] = cuenca
				df_estaciones_cercanas.loc[estacion_buffer, 'File_name'] = data_cuenca.loc[estacion_buffer, 'File_Name']
				df_estaciones_cercanas.loc[estacion_buffer, 'Estación IDEAM cercana'] = gdf_within_estacion.index[0]

				#Abrir serie de IDEAM
				dpto = data_ideam_cut.loc[gdf_within_estacion.index[0], 'DEPARTAMENTO']
				code_estacion = gdf_within_estacion.index[0].split(' ')[-1].replace('[', '').replace(']', '')
				name_estacion = gdf_within_estacion.index[0]
				
				ruta_series_ideam = f'{ruta_datos}IDEAM_unido/{dpto}/'
				name_file_ideam = f'{dpto.lower()}_{code_estacion}.csv'
				data_estacion_ideam = pd.read_csv(f'{ruta_series_ideam}{name_file_ideam}', index_col = 0, parse_dates = True)
				df_estacion_ideam = data_estacion_ideam.loc[:, ['Valor']]

				#abre serie ISAGEN
				ruta_series_isagen = f'{ruta_estaciones_isagen}01_ISAGEN/PPT/'

				name_file_isagen = f"{data_cuenca.loc[estacion_buffer, 'File_Name']}.csv"
				data_estacion_isagen_original = pd.read_csv(f'{ruta_series_isagen}{name_file_isagen}',index_col = 0, parse_dates = True)
				data_estacion_isagen_original.loc[data_estacion_isagen_original['Unnamed: 2'] != 51, 'Valor'] = np.nan
				#Verifica que por lo menos haya un valor válido en la serie intradiaria
				data_estacion_isagen = data_estacion_isagen_original.loc[:,['Valor']].resample('D').sum(min_count=1)
				
				#establece fechas en común
				fechas_comunes = df_estacion_ideam.index.intersection(data_estacion_isagen.index)

				df_estacion_ideam = df_estacion_ideam.loc[fechas_comunes]
				data_estacion_isagen = data_estacion_isagen.loc[fechas_comunes]

				mask = df_estacion_ideam.notna() & data_estacion_isagen.notna()

				df_estacion_ideam = df_estacion_ideam[mask]
				data_estacion_isagen = data_estacion_isagen[mask]

				
				fechas_min = [data_estacion_isagen.index[0], df_estacion_ideam.index[0]]
				fechas_max = [data_estacion_isagen.index[-1], df_estacion_ideam.index[-1]]
				fi = np.nanmin(fechas_min); ff = np.nanmax(fechas_max)

				val_max = max(np.nanmax(data_estacion_isagen['Valor']), np.nanmax(df_estacion_ideam['Valor']))

				
				#Grafica series para comparar 
				fig = plt.figure(figsize=(15, 8)) 
				gs = gridspec.GridSpec(2, 2, height_ratios=[1.5, 1])  # La primera fila más alta

				ax1 = fig.add_subplot(gs[0, :])  # Ocupa toda la primera fila
				ax1.plot(df_estacion_ideam, label = 'IDEAM', color = 'red', alpha = 1)
				ax1.plot(data_estacion_isagen, label = 'ISAGEN', color = 'k', alpha = 0.5)
				ax1.set_ylabel('PPT [mm/día]')
				ax1.set_title(f' Series ISAGEN {estacion_buffer} -IDEAM {name_estacion}', fontsize = 16, fontweight = 'bold')
				ax1.set_xlim(fi, ff)
				ax1.set_ylim(0, val_max)
				ax1.legend(loc= 'best')

				#Histogramas
				ax2 = fig.add_subplot(gs[1, 0]) 
				ax2.hist(df_estacion_ideam, bins=30, alpha=0.5, label='IDEAM', color='red', density=True)
				ax2.hist(data_estacion_isagen, bins=30, alpha=0.5, label='ISAGEN', color='k', density=True)
				ax2.set_xlabel('PPT [mm/día]')
				ax2.set_ylabel('Densidad')

				#Scatter
				ax3 = fig.add_subplot(gs[1, 1]) 
				sc = ax3.scatter(data_estacion_isagen, df_estacion_ideam,c = data_estacion_isagen['Valor'], cmap='viridis', alpha=0.7)
				ax3.set_xlabel('PPT ISAGEN [mm/día]')
				ax3.set_ylabel('PPT IDEAM [mm/día]')
				cbar = fig.colorbar(sc, ax=ax3)
				cbar.set_label('PPT [mm/día]')


				ruta_save = f'{ruta_fig}3_Est_ISAGEN/0_Cercanas_IDEAM/1_Compara/{cuenca}/'
				if not os.path.isdir(ruta_save): os.mkdir(ruta_save)
				name_fig = f'PPT_{estacion_buffer}_Series_{cuenca}.png'
				plt.savefig(f'{ruta_save}{name_fig}', bbox_inches='tight', dpi=150)
				plt.close()
