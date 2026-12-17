# Exercise 2 - Titanic dashboard with Power BI

Dataset: **Titanic - Machine Learning from Disaster** (Kaggle), file `train.csv`, saved here as `titanic_raw.csv`.
891 passengers, 12 columns. It has missing values (`Age` 177, `Cabin` 687, `Embarked` 2), so it needs cleaning.

The finished report is `titanic_dashboard.pbix` (open it with Power BI Desktop).

## 1. Cleaning with pandas

```bash
cd codigo
.venv/bin/python ejercicio2_titanic/main.py     # Windows: .venv\Scripts\python ejercicio2_titanic\main.py
```

Menu: `1` shows the raw dataset (nulls, duplicates), `2` cleans it and writes `titanic_limpio.csv`, `3` prints the
survival rates to check the dashboard.

What option 2 does:

- Drops `Cabin` (77% nulls), `Ticket` and `Name`.
- Fills `Age` with the median of its class and sex, and `Embarked` with the most common port (S).
- Adds `Superviviente` (Sí/No), `Clase`, `Sexo`, `Puerto` in Spanish, `GrupoEdad` (+ `OrdenEdad` to sort it), `TamañoFamilia` and `ViajaSolo`.
- Result: 891 rows, 14 columns, 0 nulls.

## 2. Dashboard in Power BI Desktop

1. **Home → Get data → Text/CSV** → `titanic_limpio.csv` → **Transform data**.
2. Check the types: `Edad` and `Tarifa` Decimal number, `Sobrevivio`/`TamañoFamilia` Whole number, the rest Text.
   If `Edad` shows 220 instead of 22.0: right-click → **Change Type → Using Locale…** → *English (United States)*.
   **Home → Close & Apply**.
3. **Home → New measure** (one at a time):
   ```DAX
   Pasajeros = COUNTROWS(titanic_limpio)
   Supervivientes = SUM(titanic_limpio[Sobrevivio])
   Tasa supervivencia = DIVIDE([Supervivientes], [Pasajeros])
   ```

   Select `Tasa supervivencia` → **Measure tools → Format → Percentage**, 1 decimal.
4. **3 Cards**: `Pasajeros`, `Supervivientes`, `Tasa supervivencia`.
5. **Clustered column chart**: X-axis `Clase`, Y-axis `Tasa supervivencia`, Legend `Sexo`.
6. **Clustered bar chart**: Y-axis `GrupoEdad`, X-axis `Tasa supervivencia`, Legend `Sexo`.
   To keep the groups in age order: select `GrupoEdad` in the Data pane → **Column tools → Sort by column → OrdenEdad**.
7. **Donut chart**: Legend `Superviviente`, Values `Pasajeros`.
8. **Stacked column chart**: X-axis `Puerto`, Y-axis `Pasajeros`, Legend `Clase`.
9. **Slicers**: `Clase`, `Sexo` and `Puerto` (list with checkboxes, in a column on the right). They filter every visual,
   e.g. ticking *3ª clase* gives 491 passengers, 119 survivors and 24.2%.
10. Title with **Insert → Text box** ("DASHBOARD TITANIC"), arrange everything and **File → Save as** `titanic_dashboard.pbix` here.

## Expected results

Total: 891 passengers, 342 survivors, **38.4%**.

| Survival %      | Hombre | Mujer | Total |
| --------------- | ------ | ----- | ----- |
| 1ª clase       | 36.9   | 96.8  | 63.0  |
| 2ª clase       | 15.7   | 92.1  | 47.3  |
| 3ª clase       | 13.5   | 50.0  | 24.2  |
| **Total** | 18.9   | 74.2  | 38.4  |

By age group: Niño 58.0 · Joven 32.1 · Adulto 41.5 · Mayor 34.4.
By port: Cherbourg 55.4 · Queenstown 39.0 · Southampton 33.9. Alone 30.4 vs with family 50.6.
