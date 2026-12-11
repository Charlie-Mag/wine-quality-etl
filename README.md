# Wine Quality ETL

This project asks whether wines with higher alcohol content are more
likely to score 7 or higher, and whether the pattern differs between
red and white wines.

## Data

The two input CSV files are in `Data/`. They come from the
[UCI Wine Quality dataset](https://archive.ics.uci.edu/dataset/186/wine+quality).

## What the pipeline does

1. Reads the red and white wine CSV files.
2. Groups wines by their color and their alcohol content. The groups are under 10%,
   10% to under 12%, and 12% or higher. It calculates the percentage
   that scored 7 or higher in each group.
3. Saves the results to `output/wine_quality_by_alcohol.csv`.

## Architecture

![Wine quality ETL architecture diagram](assets/architecture.png)

## Run with Docker

Start Docker and run these commands from the project folder.

Build the image:

```bash
docker build -t wine-quality-etl .
```

Run the pipeline:

```bash
docker run --rm -v "$PWD/output:/app/output" wine-quality-etl
```

Run the five automated tests:

```bash
docker run --rm wine-quality-etl python3 -m unittest discover -s tests -v
```

## Results

The percentage scoring 7 or higher rose across the three alcohol groups
for both wine colors. It went from 1.8% to 46.3% for red wines and from
7.5% to 51.4% for white wines. The full six-row result is in
`output/wine_quality_by_alcohol.csv`.

## License

The project code is licensed under the [MIT License](LICENSE).
The wine data comes from the [UCI Wine Quality dataset](https://archive.ics.uci.edu/dataset/186/wine+quality) and is distributed under the terms listed on the dataset page.