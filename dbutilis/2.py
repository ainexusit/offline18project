import json
import csv
import pymysql
from log_config.get_logger import get_logger_config
logger = get_logger_config("main.py")


class EmpDataProcessor:
    def __init__(self):
        try:
            with open("config.json", "r") as f:
                self.config = json.load(f)

        except FileNotFoundError:
            logger.error("config.json not found")

    def connect_to_db(self):
        try:
            self.conn =  pymysql.connect(host=self.config['host'],
                                         user=self.config['user'],
                                         password=self.config['password'],
                                         port=self.config['port'],
                                         database=self.config['database'])
            self.cursor = self.conn.cursor()
            return self.conn, self.cursor

        except pymysql.Error as e:
            logger.error(e)


    def data_retriever(self):
        try:

            with open(r"data.csv", "r") as f:
                reader = csv.DictReader(f)
                data = list(reader)
            return data

        except pymysql.Error as e:
            logger.error(e)

    def insert_data(self):
        self.conn, self.cursor = self.connect_to_db()
        logger.info("database connected")
        data = self.data_retriever()
        for row in data:
            query = "insert into emp values({},'{}')".format(row['id'], row['name'])
            logger.info(query)
            logger.info("data inserted")
            self.cursor.execute(query)
            self.conn.commit()
        logger.info("data inserted")
        self.cursor.close()
        logger.info("connection closed")
        self.conn.close()

if __name__ == '__main__':
    EmpDataProcessor().insert_data()
