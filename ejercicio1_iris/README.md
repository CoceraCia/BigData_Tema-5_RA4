# Exercise 1 - Iris dashboard with Power BI

The finished report is `iris_dashboard.pbix` (open it with Power BI Desktop).

`iris.csv` is the original UCI file (`iris.data`): 150 flowers, 50 per species, no header row.
Columns in order: sepal length, sepal width, petal length, petal width (cm) and species.

## Steps in Power BI Desktop

1. **Home → Get data → Text/CSV** → `iris.csv` → **Transform data** (not *Load*).
2. In Power Query, double-click each header to rename `Column1..Column5` to
   `LongitudSepalo`, `AnchoSepalo`, `LongitudPetalo`, `AnchoPetalo`, `Especie`.
3. Data types: Power BI already detects the 4 measures as **Decimal number** and `Especie` as **Text** (check the
   1.2 / ABC icons on the headers).
   - If the values show up as 51 instead of 5.1 (Windows in Spanish uses a comma), undo and use
     right-click on the header → **Change Type → Using Locale…** → Decimal number + *English (United States)*.
4. **Add Column → Custom column** → name `DiferenciaPetalos`, formula `[LongitudPetalo] - [AnchoPetalo]` → OK.
   Set its type to Decimal number too.
5. **Add Column → Index column → From 1** and rename it `Id` (needed for the scatter chart, see step 7).
6. **Home → Close & Apply**.
7. **Scatter chart**: X Axis `LongitudSepalo`, Y Axis `AnchoSepalo`, Values `Id`, Legend `Especie`.
   Without `Id` in *Values* Power BI sums everything and you only get one point.
8. **Histogram**: Power BI has no histogram visual, so: in the *Data* pane right-click `LongitudPetalo` →
   **New group** → Group type *Bin*, Bin size `0.5` → OK. Then a **Clustered column chart** with
   X-axis `LongitudPetalo (bins)` and Y-axis `Id` → *Count*.
9. **Matrix** (the "pivot table"): Rows `Especie`, Values `LongitudPetalo` (Sum), `LongitudPetalo` again
   (arrow → *Average*) and `DiferenciaPetalos` (arrow → *Average*).
10. **Slicer** with `Especie` (Format → Slicer settings → Style *Tile* looks nicer). Clicking a species filters the rest.
11. Add a title (**Insert → Text box**, "DASHBOARD IRIS"), arrange the visuals and **File → Save as** `iris_dashboard.pbix` in this folder.

## Expected results (to check the visuals)

| Especie | Sum LongitudPetalo | Average LongitudPetalo | Average DiferenciaPetalos |
|---|---|---|---|
| Iris-setosa | 73.2 | 1.46 | 1.22 |
| Iris-versicolor | 213.0 | 4.26 | 2.93 |
| Iris-virginica | 277.6 | 5.55 | 3.53 |
| **Total** | 563.8 | 3.76 | 2.56 |

Histogram (bin 0.5): 1.0 → 23, 1.5 → 27, 2.0/2.5 → 0, 3.0 → 3, 3.5 → 8, 4.0 → 18, 4.5 → 25, 5.0 → 18, 5.5 → 17, 6.0 → 7, 6.5 → 4.
