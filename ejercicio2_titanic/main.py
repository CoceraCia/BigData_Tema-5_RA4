# EJERCICIO 2: Visualización de Datos con un Dataset de Kaggle
# Elige un dataset de Kaggle que te resulte interesante para explorar.
# Importa el dataset a Power BI Desktop y realiza las transformaciones necesarias para limpiarlo
# y prepararlo para la visualización.
# Crea al menos tres visualizaciones diferentes que destaquen los insights más relevantes del dataset.
# Combina las visualizaciones en un dashboard interactivo utilizando segmentaciones para filtrar los datos.
# ***La limpieza puede hacerse con pandas si se considera necesario

from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
RAW = HERE / "titanic_raw.csv"        # train.csv de la competicion Titanic de Kaggle
CLEAN = HERE / "titanic_limpio.csv"   # el que se carga en Power BI


def cargar():
    return pd.read_csv(RAW)


def ver_original(df):
    print(f"\nFilas: {df.shape[0]}  Columnas: {df.shape[1]}")
    print(f"Duplicados: {df.duplicated().sum()}")
    print("\nNulos por columna:")
    nulos = df.isna().sum()
    print(nulos[nulos > 0].to_string())
    print("\nPrimeras filas:")
    print(df.head().to_string())


def limpiar(df):
    df = df.copy()

    # Cabin tiene un 77% de nulos y Ticket/Name no aportan nada a las graficas -> fuera
    df = df.drop(columns=["Cabin", "Ticket", "Name"])

    # Edad: 177 nulos. Relleno con la mediana de su clase y sexo (no es lo mismo una mujer de 1a que un hombre de 3a)
    df["Age"] = df["Age"].fillna(df.groupby(["Pclass", "Sex"])["Age"].transform("median"))

    # Embarked: solo 2 nulos -> el puerto mas comun (Southampton)
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

    # Columnas nuevas para el dashboard
    df["Superviviente"] = df["Survived"].map({1: "Sí", 0: "No"})
    df["Clase"] = df["Pclass"].map({1: "1ª clase", 2: "2ª clase", 3: "3ª clase"})
    df["Sexo"] = df["Sex"].map({"male": "Hombre", "female": "Mujer"})
    df["Puerto"] = df["Embarked"].map({"S": "Southampton", "C": "Cherbourg", "Q": "Queenstown"})
    df["GrupoEdad"] = pd.cut(df["Age"], bins=[0, 12, 25, 50, 100],
                             labels=["Niño (0-12)", "Joven (13-25)", "Adulto (26-50)", "Mayor (51+)"])
    df["OrdenEdad"] = df["GrupoEdad"].cat.codes + 1   # para ordenar los grupos en Power BI
    df["TamañoFamilia"] = df["SibSp"] + df["Parch"] + 1
    df["ViajaSolo"] = df["TamañoFamilia"].map(lambda n: "Sí" if n == 1 else "No")

    df = df.rename(columns={"PassengerId": "IdPasajero", "Survived": "Sobrevivio", "Age": "Edad",
                            "Fare": "Tarifa", "SibSp": "HermanosPareja", "Parch": "PadresHijos"})
    df["Edad"] = df["Edad"].round(1)
    return df[["IdPasajero", "Sobrevivio", "Superviviente", "Clase", "Sexo", "Edad", "GrupoEdad", "OrdenEdad",
               "HermanosPareja", "PadresHijos", "TamañoFamilia", "ViajaSolo", "Tarifa", "Puerto"]]


def resumen(df):
    tasa = lambda col: (df.groupby(col, observed=True)["Sobrevivio"].mean() * 100).round(1)
    print(f"\nPasajeros: {len(df)}  Supervivientes: {df['Sobrevivio'].sum()}  "
          f"Tasa: {df['Sobrevivio'].mean() * 100:.1f}%")
    for col in ["Sexo", "Clase", "GrupoEdad", "ViajaSolo", "Puerto"]:
        print(f"\n% supervivencia por {col}:")
        print(tasa(col).to_string())
    print("\n% supervivencia por clase y sexo:")
    print((df.pivot_table(index="Clase", columns="Sexo", values="Sobrevivio") * 100).round(1).to_string())


def main():
    df = cargar()
    while True:
        print("\n----- MENU -----")
        print("1. Ver dataset original (nulos, duplicados...)")
        print("2. Limpiar y guardar titanic_limpio.csv")
        print("3. Resumen de supervivencia (para comprobar el dashboard)")
        print("0. Salir")
        match input("Opcion: ").strip():
            case "1":
                ver_original(df)
            case "2":
                limpio = limpiar(df)
                limpio.to_csv(CLEAN, index=False, encoding="utf-8")
                print(f"\nGuardado {CLEAN.name}: {limpio.shape[0]} filas, {limpio.shape[1]} columnas, "
                      f"nulos: {limpio.isna().sum().sum()}")
            case "3":
                resumen(limpiar(df))
            case "0":
                print("Bye! Y cuidado con los icebergs 🧊")
                break
            case _:
                print("Opcion no valida")


if __name__ == "__main__":
    main()
