# Seleción de caso de uso: Prevención de Infartos
Como parte de Raadme se detalla el progreso de commits durante el desarrollo del proyecto.
El alcance del proyecto sera hasta el avance similiar logrado durante el curso hasta la Unidad 05.

## 2607022148_Unit02_Tailoring_Ongoing2
• Todavia sin ejecutar preprocessing se realizan las siguietes acciones
• Notebook creation
• Nuevas librerias de notebooks integradas en src/main
• Se identifican variables aceptables en notebook y coinciden con el cambio ya realizado en Data_Loader Row 10.
• No se puede identificar donde se realizara el tratamiento de IMC (Header en Notebook) o Transformacion de Variables (Header en Notebook).
• Se detiene el proceso debido a que no esta siendo posible identificar como llevara el tratamiento de datos en preprocessing. Se requiere ayuda externa, se guarda progreso como otro commit.


## 2606282045_Unit02_Tailoring_Ongoing
Creación test/_init__
Adaptación de data_loader para data set de preveción de infartos para tomar en cuenta solo datos numericos
Data_Loader Row 10
COLUMNAS_REQUERIDAS = {
    'Edad', 'Flag_hipertension',	#'Genero', 
    'Flag_problem_cardiaco',		#'Estados_civil', 'Tipo_trabajo',
    'Promedio_nivel_glucosa',		#'Zona_residencia', 
    'IMC', 'Flag_fumador',
    'Default',  #cambio de Ataque_cardiaco a default y cambio en data set de header ataque_cardiaco a Default
}

Data_Loader Row 39 - logger.info('Distribucion Default: %s', df['Default'].value_counts().to_dict())

Modificación en main.py Row 19  - TARGET = 'Default'

Preprocessing.py modificado Row 39

Features Row 41 a 48 se transforma a comentario no se ejecutan bins de dependientes

Pending to solve in preprocessing row 45: 'set' object has no attribute 'items'

## 2606281948_Unit02_SetUp
Creación unidad 02, y carpetas base (data, notebooks, src y test)
Insertar Dataset prevención de infartos y cambio de nombre a df.csv
Creación de archivos python (data_loader, preprocessing, features, train, main)
Creación de archivos python (test_preprocessing, test_features)
Listo para realizar primera corrida y pruebas

## 2606281935_Unit01_Complete
Unidad 01 completada

## 2606281857_Readme_creation
Commit format
YYMMDDHHMM_Commit_Description