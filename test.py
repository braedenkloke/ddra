import configparser
import pandas as pd

from pyspn.components import spn_visualization, spn_io

from components.ModelExtractor import ModelExtractor

config = configparser.ConfigParser()
config.read('cs_two_station.ini')

event_log = pd.read_csv('raw_data/test/event_log.csv', sep=";", converters={"order_id":str}, parse_dates=["timestamp"], dayfirst=True)
state_log = pd.read_csv('raw_data/test/state_log.csv', sep=";", parse_dates=["timestamp"], dayfirst=True)

mg = ModelExtractor(event_log, state_log, config)
rel_model = mg.extract_model()

print(type(rel_model))
print(str(rel_model))

print("done")
