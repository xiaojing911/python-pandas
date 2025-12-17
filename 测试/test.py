
import pandas as pdd
import datetime as dt

bike = pdd.read_csv("/home/xiaojing/git/python-pandas/数据/bike_rides.csv")

bike["开始时间"] = pdd.to_datetime(bike["开始时间"])

bike["hour"] = bike["开始时间"].dt.hour