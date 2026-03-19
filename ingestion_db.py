import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine('sqlite:///inventory.db')

def ingest_db(df, table_name, engine ):
    df.to_sql(
        table_name,
        con=engine ,
        if_exists='replace',
        index=False
    )


for file in os.listdir('data'):
    print(file)


#this function loads csv data as dataframe and ingest it into db
def load_raw_data() :
    start = time.time()
    for file in os.listdir('data'):
        if '.csv' in file:
            df = pd.read_csv('data/'+file)
            logging.info(f'Ingesting {file} into database')
            ingest_csv_in_chunks(
                'data/' + file,
                file[:-4],
                engine
            )
    end = time.time()
    total_time = (end - start) / 60
    logging.info('------------------------Ingestion complete--------------------')
    logging.info(f'Total time taken: {total_time} minutes')



def ingest_csv_in_chunks(csv_path, table_name, engine, chunksize=500):
    first = True
    for chunk in pd.read_csv(csv_path, chunksize=chunksize):
        chunk.to_sql(
            table_name,
            con=engine,
            if_exists='replace' if first else 'append',
            index=False
            # ❌ no method='multi' for SQLite
        )
        first = False


if __name__ == '__main__':
    load_raw_data()
    