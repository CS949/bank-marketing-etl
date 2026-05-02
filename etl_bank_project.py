import pandas as pd
from sqlalchemy import create_engine


def run_etl():
    print("ETL started...")

    # --- Step 1: Load data ---
    try:
        df = pd.read_csv("data/bank.csv")
        print("File loaded. Rows:", len(df))
    except Exception as e:
        print("Error loading file:", e)
        return

    # --- Step 2: Quick look ---
    print("Columns found:", list(df.columns))

    # --- Step 3: Cleaning ---
    df.drop_duplicates(inplace=True)

    # filling missing values (keeping it simple)
    df.fillna("unknown", inplace=True)

    # --- Step 4: Fix target column ---
    # dataset sometimes uses 'deposit' instead of 'y'
    if 'deposit' in df.columns:
        df.rename(columns={'deposit': 'y'}, inplace=True)

    # just to be safe
    if 'y' not in df.columns:
        print("Target column not found. Check dataset.")
        return

    df['y'] = df['y'].map({'yes': 1, 'no': 0})

    # --- Step 5: Feature engineering ---
    # checking if customer was contacted before
    if 'pdays' in df.columns:
        df['contacted_before'] = df['pdays'].apply(
            lambda x: 0 if x == -1 else 1
        )

    # --- Step 6: Some quick KPIs ---
    try:
        conversion = round(df['y'].mean(), 3)
        avg_duration = round(df['duration'].mean(), 2)

        print("Conversion rate:", conversion)
        print("Avg duration:", avg_duration)
    except:
        print("Could not calculate KPIs")

    # --- Step 7: Load into MySQL ---
    try:
        # engine = create_engine("mysql+pymysql://root:password@localhost/bank_db")
        engine = create_engine("mysql+pymysql://root:@localhost/bank_db")

        df.to_sql("campaign_data", con=engine,
                  if_exists='replace', index=False)

        print("Data pushed to MySQL")
    except Exception as e:
        print("Database error:", e)

    print("ETL finished.")


if __name__ == "__main__":
    run_etl()